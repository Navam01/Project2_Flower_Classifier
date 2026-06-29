# Project 2 - Flower Classifier

## Task 6 - Improve the Model with Feature Scaling and Evaluation

## 📌 Objective

The objective of this task is to improve the performance of the k-Nearest Neighbors (k-NN) classifier by applying **Feature Scaling** using MinMaxScaler and evaluating the model using different performance metrics.

---

## 📚 About Feature Scaling

k-NN is a distance-based algorithm. If one feature has much larger values than another, it can dominate the distance calculation.

Feature Scaling ensures that all features contribute equally to the model by converting them to a common range (0 to 1).

This project uses **MinMaxScaler** from Scikit-learn.

---

## 🛠 Technologies Used

- Python 3
- Scikit-learn

---

## 📚 Steps Performed

1. Loaded the Iris dataset.
2. Split the dataset into training and testing sets.
3. Trained a k-NN classifier without feature scaling.
4. Calculated the model accuracy.
5. Applied MinMaxScaler to normalize the data.
6. Trained another k-NN classifier using the scaled data.
7. Compared the accuracy before and after scaling.
8. Generated a Classification Report.
9. Displayed the Confusion Matrix.

---

## ▶️ Run the Program

```bash
python task6_feature_scaling_evaluation.py
```

---

## 📊 Sample Output

```text
===== Before Feature Scaling =====
Accuracy: 97.78%

===== After Feature Scaling =====
Accuracy: 100.00%
```

---

## 📖 Evaluation Metrics

### Accuracy
Measures the percentage of correct predictions made by the model.

### Classification Report
Provides:

- Precision
- Recall
- F1-score
- Support

for each flower species.

### Confusion Matrix

Shows:

- Correct classifications
- Incorrect classifications
- Which flower species were confused with others

---

## 📁 Project Structure

```
Project2_Flower_Classifier/
│
├── Task4_Prepare_Data/
│
├── Task5_Train_kNN/
│
├── Task6_Feature_Scaling/
│   ├── task6_feature_scaling_evaluation.py
│   └── README.md
```

---

## 🎯 Learning Outcomes

After completing this task, I learned how to:

- Apply Feature Scaling using MinMaxScaler.
- Improve the performance of a k-NN classifier.
- Evaluate a machine learning model using Accuracy.
- Interpret a Classification Report.
- Understand and analyze a Confusion Matrix.

---

## 👨‍💻 Author

**Your Name**

Machine Learning Internship