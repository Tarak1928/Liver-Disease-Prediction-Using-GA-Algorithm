from flask import Flask, render_template, request, redirect, session
import os
import numpy as np
import mysql.connector
import matplotlib
matplotlib.use("Agg")  # non-interactive backend, safe for use inside Flask's worker thread
import matplotlib.pyplot as plt
import tensorflow as tf
import cv2

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# ==================================================
# Flask App Configuration
# ==================================================

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "liver_ai_secret_key")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")
GRADCAM_FOLDER = os.path.join(BASE_DIR, "static/gradcam")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(GRADCAM_FOLDER, exist_ok=True)

IMG_SIZE = 128   # MUST match training size

# ==================================================
# Load Trained CNN Model
# ==================================================

MODEL_PATH = os.environ.get("MODEL_PATH", "ga_optimized_cnn_liver_cancer_model.h5")
MODEL_URL = os.environ.get("MODEL_URL")
# If a remote model URL is provided (e.g., private S3/Blob URL), download it at startup
if MODEL_URL and not os.path.exists(MODEL_PATH):
    try:
        import urllib.request
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    except Exception as e:
        print("Warning: could not download model from MODEL_URL:", e)

model = load_model(MODEL_PATH)

# Keras 3 quirk: a Sequential model loaded from .h5 doesn't have its
# symbolic call graph built until it's been called with a symbolic
# Input tensor. Without this, `model.output` / `model.get_layer(...).output`
# used in Grad-CAM raises "has never been called and thus has no defined output."
_dummy_input = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
model(_dummy_input)

CLASS_NAMES = [
    "Angiosarcoma",
    "Cholangiocarcinoma",
    "Healthy",
    "Hemangioma",
    "Hepatocellular_Carcino"
]

# ==================================================
# MySQL Database Connection
# ==================================================

DB_HOST = os.environ.get("DB_HOST")
DB_USER = os.environ.get("DB_USER")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_NAME = os.environ.get("DB_NAME")

db = None
cursor = None
if DB_HOST and DB_USER and DB_PASSWORD and DB_NAME:
    try:
        db = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cursor = db.cursor()
    except Exception:
        db = None
        cursor = None

# Helper DB functions that safely handle absence of a DB (useful on Render until a managed DB is configured)
def db_fetchone(query, params=None):
    if cursor is None:
        return None
    cursor.execute(query, params or ())
    return cursor.fetchone()

def db_fetchall(query, params=None):
    if cursor is None:
        return []
    cursor.execute(query, params or ())
    return cursor.fetchall()

def db_commit_execute(query, params=None):
    if cursor is None or db is None:
        return
    cursor.execute(query, params or ())
    db.commit()

# ==================================================
# Utility: Grad-CAM Generator
# ==================================================

def generate_gradcam(model, img_array, img_path, class_index):
    # Find last Conv2D layer
    last_conv_layer = None
    for layer in reversed(model.layers):
        if isinstance(layer, tf.keras.layers.Conv2D):
            last_conv_layer = layer.name
            break

    # Keras 3 quirk: for Sequential models, model.get_layer(name).output
    # is not reliably connected to model.input in the same graph, even
    # after warming the model up. The robust fix is to rebuild a fresh
    # functional graph by explicitly threading a new Input tensor
    # through every layer, capturing the conv layer's output as we go.
    inputs = tf.keras.Input(shape=img_array.shape[1:])
    x = inputs
    conv_output_tensor = None
    for layer in model.layers:
        x = layer(x)
        if layer.name == last_conv_layer:
            conv_output_tensor = x
    outputs = x

    grad_model = tf.keras.models.Model(
        inputs=inputs,
        outputs=[conv_output_tensor, outputs]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = predictions[:, class_index]

    grads = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]

    # Compute heatmap
    heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)

    heatmap = np.maximum(heatmap, 0)

    max_val = np.max(heatmap)
    if max_val != 0:
        heatmap /= max_val

    # Convert to NumPy safely
    if hasattr(heatmap, "numpy"):
        heatmap = heatmap.numpy()

    # Load original image
    img = cv2.imread(img_path)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

    heatmap = cv2.resize(heatmap, (IMG_SIZE, IMG_SIZE))
    heatmap = np.uint8(255 * heatmap)
    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

    overlay = cv2.addWeighted(img, 0.6, heatmap, 0.4, 0)

    gradcam_path = os.path.join("static/gradcam", "gradcam.png")
    cv2.imwrite(gradcam_path, overlay)

    return "static/gradcam/gradcam.png"


# ==================================================
# Routes
# ==================================================

# ---------- Landing Page ----------
@app.route("/")
def landing():
    return render_template("landing.html")

# ---------- Login ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Admin login
        if username == "admin" and password == "admin":
            session["user"] = "admin"
            session["role"] = "admin"
            return redirect("/admin")

        user = db_fetchone(
            "SELECT username FROM users WHERE username=%s AND password=%s",
            (username, password)
        )

        if user:
            session["user"] = username
            session["role"] = "user"
            return redirect("/dashboard")

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# ---------- Register ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        db_commit_execute("""
            INSERT INTO users
            (full_name, username, email, phone, gender, age, password)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, (
            request.form["full_name"],
            request.form["username"],
            request.form["email"],
            request.form["phone"],
            request.form["gender"],
            request.form["age"],
            request.form["password"]
        ))
        return redirect("/login")

    return render_template("register.html")

# ---------- User Dashboard ----------
@app.route("/dashboard")
def dashboard():
    if session.get("role") != "user":
        return redirect("/login")

    history = db_fetchall(
        "SELECT * FROM predictions WHERE username=%s ORDER BY created_at DESC",
        (session["user"],)
    )
    return render_template("dashboard.html", history=history)

# ---------- Prediction ----------
@app.route("/predict", methods=["POST"])
def predict():
    if session.get("role") != "user":
        return redirect("/login")

    file = request.files["image"]
    filename = file.filename
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    img = image.load_img(file_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    preds = model.predict(img_array)[0]

    # Cast numpy types to native Python types before using them anywhere
    # that touches MySQL (mysql-connector's C extension can't serialize
    # numpy scalar types like numpy.float32 / numpy.int64).
    class_index = int(np.argmax(preds))
    prediction = CLASS_NAMES[class_index]
    confidence = float(round(preds[class_index] * 100, 2))

    # Save prediction history
    db_commit_execute("""
        INSERT INTO predictions
        (username, image_path, prediction, confidence)
        VALUES (%s,%s,%s,%s)
    """, (
        session["user"],
        f"static/uploads/{filename}",
        prediction,
        confidence
    ))

    # Confidence chart
    plt.figure(figsize=(6, 4))
    plt.bar(CLASS_NAMES, preds)
    plt.xticks(rotation=45)
    plt.tight_layout()
    chart_path = os.path.join(GRADCAM_FOLDER, "confidence.png")
    plt.savefig(chart_path)
    plt.close()

    # Grad-CAM
    gradcam_img = generate_gradcam(
        model, img_array, file_path, class_index
    )

    return render_template(
        "result.html",
        prediction=prediction,
        confidence=confidence,
        image_path=f"static/uploads/{filename}",
        chart="static/gradcam/confidence.png",
        gradcam=gradcam_img
    )

# ---------- Admin Panel ----------
@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return redirect("/login")

    data = db_fetchall("SELECT * FROM predictions ORDER BY created_at DESC")
    return render_template("admin.html", data=data)

# ---------- Logout ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ==================================================
# Run Application
# ==================================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)