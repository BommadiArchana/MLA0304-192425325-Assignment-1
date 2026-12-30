
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Set random seeds for reproducibility
np.random.seed(7)
tf.random.set_seed(7)

# -----------------------------------
# PART 1: REPRESENT ROBOT STATES
# -----------------------------------

# Features: row, column, distance to goal, obstacle nearby
robot_states = np.array([
    [0, 0, 4, 0],
    [0, 1, 3, 0],
    [1, 1, 2, 1],
    [2, 1, 1, 0]
], dtype=float)

actions = ["UP", "DOWN", "LEFT", "RIGHT", "WAIT"]

print("WAREHOUSE ROBOT STATES")
print("------------------------------")

for index, state in enumerate(robot_states):
    print(f"State {index}: {state}")
    print("Available Actions:", actions)
    print()

# -----------------------------------
# PART 2: NEURAL NETWORK
# -----------------------------------

# Sample state features
X = np.array([
    [0, 0, 4, 0],
    [0, 1, 3, 0],
    [1, 1, 2, 1],
    [2, 1, 1, 0],
    [2, 2, 0, 0],
    [1, 2, 1, 1],
    [3, 1, 2, 0],
    [3, 2, 1, 0]
], dtype=np.float32)

# Illustrative target state values
y = np.array([
    0.1, 0.3, -0.2, 0.7,
    1.0, 0.2, 0.4, 0.8
], dtype=np.float32)

# Build neural network
model = keras.Sequential([
    layers.Input(shape=(4,)),
    layers.Dense(16, activation="relu"),
    layers.Dense(8, activation="relu"),
    layers.Dense(1)
])

# Compile model
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.01),
    loss="mse"
)

# Train model
print("TRAINING NEURAL NETWORK...")
history = model.fit(
    X, y,
    epochs=120,
    verbose=0
)

# -----------------------------------
# PART 3: DISPLAY MODEL
# -----------------------------------

print("\nNEURAL NETWORK ARCHITECTURE")
model.summary()

# Predict state values
predictions = model.predict(X, verbose=0).flatten()

print("\nESTIMATED NAVIGATION STATE VALUES")
for i, value in enumerate(predictions):
    print(f"State {i}: {value:.3f}")

# -----------------------------------
# PART 4: PLOT TRAINING LOSS
# -----------------------------------

plt.plot(history.history["loss"])
plt.title("Neural Network Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error")
plt.grid(True)
plt.savefig("task-9-training-loss.png")
plt.show()

print("\nTraining completed successfully.")
print("Training loss graph saved.")
