# Task 4: Prepare the Data (Split into Train/Test)

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load the Iris dataset
iris = load_iris()

# Features (Sepal Length, Sepal Width, Petal Length, Petal Width)
X = iris.data

# Target labels (0 = Setosa, 1 = Versicolor, 2 = Virginica)
y = iris.target

# Split the dataset into training (70%) and testing (30%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=1
)

# Display dataset information
print("===== Iris Dataset Information =====")
print(f"Total Samples      : {len(X)}")
print(f"Number of Features : {X.shape[1]}")
print(f"Training Samples   : {X_train.shape[0]}")
print(f"Testing Samples    : {X_test.shape[0]}")

# Display sample data
print("\n===== First Training Sample =====")
print("Features:", X_train[0])
print("Label   :", y_train[0])

# Display target names
print("\nFlower Species:")
for i, name in enumerate(iris.target_names):
    print(f"{i} -> {name}")