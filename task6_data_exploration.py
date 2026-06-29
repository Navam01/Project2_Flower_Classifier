# Task 6: Improve the Model with Feature Scaling and Evaluation

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load the Iris dataset
iris = load_iris()

# Features and target
X = iris.data
y = iris.target

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=1
)

# -------------------------------
# Train k-NN without Feature Scaling
# -------------------------------
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("===== Before Feature Scaling =====")
print(f"Accuracy: {accuracy * 100:.2f}%")

# -------------------------------
# Apply Feature Scaling
# -------------------------------
scaler = MinMaxScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -------------------------------
# Train k-NN on Scaled Data
# -------------------------------
knn_scaled = KNeighborsClassifier(n_neighbors=3)
knn_scaled.fit(X_train_scaled, y_train)

y_pred_scaled = knn_scaled.predict(X_test_scaled)

scaled_accuracy = accuracy_score(y_test, y_pred_scaled)

print("\n===== After Feature Scaling =====")
print(f"Accuracy: {scaled_accuracy * 100:.2f}%")

# -------------------------------
# Classification Report
# -------------------------------
print("\n===== Classification Report =====")
print(classification_report(
    y_test,
    y_pred_scaled,
    target_names=iris.target_names
))

# -------------------------------
# Confusion Matrix
# -------------------------------
print("===== Confusion Matrix =====")
print(confusion_matrix(y_test, y_pred_scaled))