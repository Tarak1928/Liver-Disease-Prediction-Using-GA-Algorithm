# ============================================================
# Liver Cancer Multiclass Image Classification
# GA-Optimized CNN (CPU & Low-Memory Safe)
# ============================================================

import os
import random
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

from sklearn.metrics import confusion_matrix, classification_report

# ============================================================
# 1. Dataset Configuration (LOW MEMORY)
# ============================================================

DATASET_DIR = "Liver_Dataset"
IMG_SIZE = 128        # Reduced size
BATCH_SIZE = 8        # Reduced batch
FINAL_EPOCHS = 10

# ============================================================
# 2. Data Augmentation & Loading
# ============================================================

datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=10,
    zoom_range=0.1,
    horizontal_flip=True
)

train_gen = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training"
)

val_gen = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False
)

NUM_CLASSES = train_gen.num_classes
CLASS_NAMES = list(train_gen.class_indices.keys())

print("Detected Classes:", CLASS_NAMES)

# ============================================================
# 3. CNN Model Builder (Used by GA)
# ============================================================

def build_cnn(filters, lr):
    model = Sequential([
        Conv2D(filters, (3,3), activation='relu',
               input_shape=(IMG_SIZE, IMG_SIZE, 3)),
        MaxPooling2D(2,2),

        Conv2D(filters * 2, (3,3), activation='relu'),
        MaxPooling2D(2,2),

        Flatten(),
        Dense(128, activation='relu'),
        Dropout(0.4),
        Dense(NUM_CLASSES, activation='softmax')
    ])

    model.compile(
        optimizer=Adam(learning_rate=lr),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    return model

# ============================================================
# 4. Genetic Algorithm Parameters (REDUCED)
# ============================================================

POPULATION_SIZE = 4
GENERATIONS = 2
ELITE_SIZE = 1

FILTER_OPTIONS = [16, 32]
LR_OPTIONS = [0.001, 0.0005]

# ============================================================
# 5. Fitness Function (CNN Accuracy)
# ============================================================

def fitness_function(individual):
    filters, lr = individual
    model = build_cnn(filters, lr)

    history = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=10,      # Very small for GA
        verbose=0
    )
    return max(history.history['val_accuracy'])

# ============================================================
# 6. GA Operators
# ============================================================

def crossover(p1, p2):
    return [
        random.choice([p1[0], p2[0]]),
        random.choice([p1[1], p2[1]])
    ]

def mutation(individual, rate=0.2):
    if random.random() < rate:
        individual[0] = random.choice(FILTER_OPTIONS)
    if random.random() < rate:
        individual[1] = random.choice(LR_OPTIONS)
    return individual

# ============================================================
# 7. Genetic Algorithm Optimization
# ============================================================

population = [
    [random.choice(FILTER_OPTIONS), random.choice(LR_OPTIONS)]
    for _ in range(POPULATION_SIZE)
]

for gen in range(GENERATIONS):
    print(f"\nGA Generation {gen + 1}")

    scored = []
    for ind in population:
        acc = fitness_function(ind)
        scored.append((ind, acc))
        print(f"Individual {ind} -> Accuracy: {acc:.4f}")

    scored.sort(key=lambda x: x[1], reverse=True)
    elites = [scored[0][0]]

    new_population = elites.copy()
    while len(new_population) < POPULATION_SIZE:
        parent1, parent2 = random.sample(elites * 2, 2)
        child = crossover(parent1, parent2)
        child = mutation(child)
        new_population.append(child)

    population = new_population

best_filters, best_lr = scored[0][0]
print("\nBest GA Parameters:")
print("Filters:", best_filters)
print("Learning Rate:", best_lr)

# ============================================================
# 8. Final CNN Training (Advanced Optimization)
# ============================================================

final_model = build_cnn(best_filters, best_lr)

early_stop = EarlyStopping(
    monitor='val_loss',
    patience=4,
    restore_best_weights=True
)

lr_scheduler = ReduceLROnPlateau(
    monitor='val_loss',
    factor=0.5,
    patience=2,
    verbose=1
)

history = final_model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=FINAL_EPOCHS,
    callbacks=[early_stop, lr_scheduler]
)

# ============================================================
# 9. Save Model
# ============================================================

final_model.save("ga_optimized_cnn_liver_cancer_model.h5")
print("Model saved successfully")

# ============================================================
# 10. Accuracy & Loss Graphs
# ============================================================

plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.plot(history.history['accuracy'], label="Train")
plt.plot(history.history['val_accuracy'], label="Validation")
plt.title("Accuracy")
plt.legend()

plt.subplot(1,2,2)
plt.plot(history.history['loss'], label="Train")
plt.plot(history.history['val_loss'], label="Validation")
plt.title("Loss")
plt.legend()

plt.show()

# ============================================================
# 11. Confusion Matrix & Classification Report
# ============================================================

val_gen.reset()
preds = np.argmax(final_model.predict(val_gen), axis=1)
true = val_gen.classes

cm = confusion_matrix(true, preds)

plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt='d',
            xticklabels=CLASS_NAMES,
            yticklabels=CLASS_NAMES,
            cmap='Blues')
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.show()

print("Classification Report:")
print(classification_report(true, preds, target_names=CLASS_NAMES))
