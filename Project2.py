import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import load_iris  # A famous starter dataset of flowers
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

print("PROJECT 2: MACHINE LEARNING PIPELINE INITIALIZED ")

# STEP 1: LOAD THE DATA 
iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names) 
y = iris.target 

print("\n[Step 1] Dataset loaded successfully.")
print(f"Total rows of data: {len(X)}")

# STEP 2: SPLIT THE DATA 
# Shuffling and splitting into 80% Training and 20% Testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("[Step 2] Data split completed: 80% Training, 20% Testing.")

# STEP 3: SCALE THE DATA 
# Balancing the scales of the numbers
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("[Step 3] Data scaled and balanced successfully.")

#STEP 4: TRAIN THE ALGORITHM
# Creating a simple K-Nearest Neighbors Classifier model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train_scaled, y_train) # Learning phase!
print("[Step 4] AI Model training complete.")

# STEP 5: VALIDATE / TEST THE AI
# Ask the AI to predict the hidden test set answers
predictions = model.predict(X_test_scaled)

# Calculate the final exam score
accuracy = accuracy_score(y_test, predictions)
print(f"\n==========================================")
print(f" FINAL MODEL ACCURACY SCORE: {accuracy * 100:.2f}%")
print(f"==========================================")