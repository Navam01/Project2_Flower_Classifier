# Task 5: Train a k-Nearest Neighbors (k-NN) Classifier

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Load the Iris dataset
iris = load_iris()

# Features (flower measurements)
X = iris.data

# Target labels (flower species)
y = iris.target

# Split the dataset into training (70%) and testing (30%)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=1
)

# Create the k-NN classifier with k = 3
knn = KNeighborsClassifier(n_neighbors=3)

# Train the model
knn.fit(X_train, y_train)

# Predict the test data
y_pred = knn.predict(X_test)

# Calculate accuracy
accuracy = knn.score(X_test, y_test)

# Display accuracy
print("===== Model Performance =====")
print(f"Test Accuracy: {accuracy * 100:.2f}%")

# Compare actual and predicted values
print("\n===== Actual vs Predicted =====")

for actual, predicted in zip(y_test[:10], y_pred[:10]):
    print(
        f"Actual: {iris.target_names[actual]:<10} "
        f"Predicted: {iris.target_names[predicted]}"
    )

# Predict a new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = knn.predict(new_flower)

print("\n===== New Flower Prediction =====")
print(f"Flower measurements: {new_flower[0]}")
print(f"Predicted Species: {iris.target_names[prediction[0]]}")