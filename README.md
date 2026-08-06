# 🩺 Liver Disease Detection using GA-Optimized CNN

A deep learning web application that classifies liver conditions from medical images into five categories using a Genetic-Algorithm-optimized Convolutional Neural Network, served through a Flask web app with user authentication, prediction history, and Grad-CAM visual explanations.

![Confusion Matrix](CM.png)

## 📋 Overview

This project detects and classifies liver disease from imaging data into the following classes:

- **Angiosarcoma**
- **Cholangiocarcinoma**
- **Healthy**
- **Hemangioma**
- **Hepatocellular Carcinoma**

The CNN architecture was tuned using a Genetic Algorithm to search hyperparameters, then trained on a labeled image dataset. The trained model is served through a Flask application that lets registered users upload a scan and receive a prediction, a confidence chart, and a Grad-CAM heatmap highlighting the regions the model focused on.

## ✨ Features

- 🔐 **User authentication** — registration and login system backed by MySQL
- 🧠 **CNN inference** — GA-optimized model (`ga_optimized_cnn_liver_cancer_model.h5`) for 5-class classification
- 🔥 **Grad-CAM visualization** — heatmap overlay showing which image regions drove the prediction
- 📊 **Confidence chart** — per-class prediction probabilities rendered with Matplotlib
- 🗂️ **Prediction history** — each user's past predictions are stored and viewable on a dashboard
- 🛠️ **Admin panel** — view all predictions made across all users

## 🏗️ Project Structure

```
Liver-Disease-Final-Project/
├── app.py                                 # Flask application (routes, inference, Grad-CAM)
├── train_model.py                         # Model training script (GA-optimized CNN)
├── ga_optimized_cnn_liver_cancer_model.h5  # Trained model weights
├── db.sql                                 # Database schema (users, predictions)
├── Database.sql                           # Extended DB schema / seed data
├── Dataset_Link.txt                       # Link to the source dataset (Kaggle)
├── requirements.bat                       # Windows dependency installer
├── App.bat                                # Windows quick-start launcher
├── CM.png                                 # Confusion matrix (model evaluation)
├── CR.png                                 # Classification report (model evaluation)
├── Graph.png                              # Training accuracy/loss curves
├── Liver_Dataset/                         # Training images, organized by class
│   ├── Angiosarcoma/
│   ├── Cholangiocarcinoma/
│   ├── Healthy/
│   ├── Hemangioma/
│   └── Hepatocellular_Carcinoma/
└── .vscode/
    └── settings.json
```

> **Note:** the `Liver_Dataset/` folder is large (2,500+ images, ~130 MB). See [Dataset](#-dataset) below for recommended handling before pushing to GitHub.

## 📈 Model Performance

| Confusion Matrix | Classification Report | Training Curves |
|:---:|:---:|:---:|
| ![CM](CM.png) | ![CR](CR.png) | ![Graph](Graph.png) |

## 🧰 Tech Stack

- **Backend:** Flask, Python
- **ML/DL:** TensorFlow / Keras, OpenCV, NumPy
- **Database:** MySQL
- **Visualization:** Matplotlib, Seaborn, Grad-CAM
- **Model tuning:** Genetic Algorithm hyperparameter search

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/liver-disease-final-project.git
cd liver-disease-final-project
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
*(Windows users can alternatively double-click `requirements.bat`.)*

### 4. Set up the database
1. Install and start MySQL.
2. Run the schema script:
   ```bash
   mysql -u root -p < db.sql
   ```
3. Update the database credentials used in `app.py` (see [Configuration](#-configuration) below) — do **not** commit real credentials to GitHub.

### 5. Download the dataset (optional — only needed to retrain)
The dataset is **not** included in this repo due to its size. Download it from the link in [`Dataset_Link.txt`](Dataset_Link.txt) and place it in a `Liver_Dataset/` folder at the project root, organized into the five class subfolders shown above.

### 6. Run the app
```bash
python app.py
```
*(Windows users can alternatively double-click `App.bat`.)*

The app will be available at `http://127.0.0.1:5000/`.

## 🔧 Configuration

`app.py` currently connects to MySQL with hardcoded credentials. Before pushing this repo publicly, replace them with environment variables so no secrets end up in your Git history:

```python
import os
db = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD", ""),
    database=os.environ.get("DB_NAME", "liver_ai"),
)
```

Then create a local `.env` file (already excluded via `.gitignore`) or set the variables in your shell before running the app.

## 🧪 Training the Model

To retrain the CNN from scratch on your own copy of the dataset:
```bash
python train_model.py
```
This trains a GA-optimized CNN at 128×128 resolution and saves evaluation artifacts (confusion matrix, classification report, training curves).

## 📊 Dataset

Source: [Liver Cancer Multiclass Dataset — Kaggle](https://www.kaggle.com/datasets/ucimachinelearning/liver-cancer-multiclass-dataset)

The dataset contains labeled liver images across 5 classes and is used for training/validation with an 80/20 split and light augmentation (rotation, zoom, horizontal flip).

## ⚠️ Disclaimer

This project is intended for **academic and research purposes only**. It is not a certified medical diagnostic tool and should not be used for real clinical decision-making.

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
