import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# STEP 1: CREATE DATA
np.random.seed(42)

data = pd.DataFrame({
    'speed': np.random.randint(20, 120, 200),
    'steering_angle': np.random.uniform(-30, 30, 200),
    'throttle': np.random.uniform(0, 1, 200),
    'brake': np.random.uniform(0, 1, 200),
    'lane_position': np.random.choice(['Left', 'Center', 'Right'], 200),
    'object_distance': np.random.randint(5, 150, 200)
})

# STEP 2: DISPLAY DATA
print("\nDataset Sample:")
print(data.head())

print("\nDataset Info:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

# STEP 3: VISUALIZATION

# Speed Distribution
plt.figure()
plt.hist(data['speed'])
plt.title("Speed Distribution")
plt.xlabel("Speed (km/h)")
plt.ylabel("Frequency")
plt.show()

# Lane Position Distribution
plt.figure()
data['lane_position'].value_counts().plot(kind='bar')
plt.title("Lane Position Distribution")
plt.xlabel("Lane Position")
plt.ylabel("Count")
plt.show()

# Speed vs Steering Angle
plt.figure()
plt.scatter(data['speed'], data['steering_angle'])
plt.title("Speed vs Steering Angle")
plt.xlabel("Speed")
plt.ylabel("Steering Angle")
plt.show()

# Object Distance Distribution
plt.figure()
plt.hist(data['object_distance'])
plt.title("Object Distance Distribution")
plt.xlabel("Distance")
plt.ylabel("Frequency")
plt.show()