# Project 2 - Flower Classifier

## Task 4 - Prepare the Data (Split into Train/Test)

## 📌 Objective

The objective of this task is to load the Iris dataset, separate the features and target labels, and split the data into training and testing sets for machine learning.

---

## 📚 About the Iris Dataset

The Iris dataset is a well-known dataset used for classification tasks.

It contains **150 flower samples** from three species:

- Setosa
- Versicolor
- Virginica

Each flower has four measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

---

## 🛠 Technologies Used

- Python 3
- Scikit-learn

---

## 📂 Features and Labels

### Features (X)

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

### Labels (y)

| Label | Flower Species |
|-------|----------------|
| 0 | Setosa |
| 1 | Versicolor |
| 2 | Virginica |

---

## 📚 Steps Performed

1. Imported the required libraries.
2. Loaded the Iris dataset.
3. Stored flower measurements as features (`X`).
4. Stored flower species as target labels (`y`).
5. Split the dataset into:
   - 70% Training Data
   - 30% Testing Data
6. Displayed dataset information and a sample training record.

---

## ▶️ Run the Program

```bash
python task4_prepare_data.py
```

---

## 📊 Sample Output

```text
===== Iris Dataset Information =====
Total Samples      : 150
Number of Features : 4
Training Samples   : 105
Testing Samples    : 45
```

---

## 📖 Explanation

- The Iris dataset contains **150 flower samples**.
- The data is divided into **105 training samples** and **45 testing samples**.
- The training data is used to train the machine learning model.
- The testing data is used to evaluate the model on unseen data.

---

## 📁 Project Structure

```
Project2_Flower_Classifier/
│
├── Task4_Prepare_Data/
│   ├── task4_prepare_data.py
│   └── README.md
```

---

## 🎯 Learning Outcomes

After completing this task, I learned how to:

- Load datasets using Scikit-learn.
- Separate features and target labels.
- Split data into training and testing sets.
- Prepare data for classification models.

---

## 👨‍💻 Author

**Your Name**

Machine Learning Internship