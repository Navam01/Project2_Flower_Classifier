# Project 2 - Flower Classifier

## Task 5 - Train a k-Nearest Neighbors (k-NN) Classifier

## 📌 Objective

The objective of this task is to build a **k-Nearest Neighbors (k-NN)** classifier using the Iris dataset. The model predicts the species of a flower based on its measurements.

---

## 📚 About the Iris Dataset

The Iris dataset contains **150 flower samples** from three species:

- Setosa
- Versicolor
- Virginica

Each sample includes four features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

---

## 🛠 Technologies Used

- Python 3
- Scikit-learn

---

## 📚 Steps Performed

1. Imported the required libraries.
2. Loaded the Iris dataset.
3. Split the dataset into training (70%) and testing (30%) sets.
4. Created a k-NN classifier with **k = 3**.
5. Trained the classifier using the training data.
6. Predicted the flower species for the test data.
7. Calculated the model accuracy.
8. Predicted the species of a new flower sample.

---

## ▶️ Run the Program

```bash
python task5_knn_classifier.py
```

---

## 📊 Sample Output

```text
===== Model Performance =====
Test Accuracy: 97.78%

===== New Flower Prediction =====
Flower measurements: [5.1, 3.5, 1.4, 0.2]
Predicted Species: setosa
```

---

## 📖 What is k-NN?

The **k-Nearest Neighbors (k-NN)** algorithm is a supervised machine learning algorithm used for classification.

It works by:

1. Calculating the distance between the new sample and all training samples.
2. Finding the **k nearest neighbors**.
3. Selecting the most common class among those neighbors.
4. Assigning that class to the new sample.

In this task, **k = 3**, meaning the model considers the three closest neighbors before making a prediction.

---

## 📁 Project Structure

```
Project2_Flower_Classifier/
│
├── Task4_Prepare_Data/
│   ├── task4_prepare_data.py
│   └── README.md
│
├── Task5_Train_kNN/
│   ├── task5_knn_classifier.py
│   └── README.md
```

---

## 🎯 Learning Outcomes

After completing this task, I learned how to:

- Load the Iris dataset.
- Split data into training and testing sets.
- Train a k-Nearest Neighbors classifier.
- Predict flower species.
- Evaluate a classification model using accuracy.

---

## 👨‍💻 Author

**Your Name**

Machine Learning Internship