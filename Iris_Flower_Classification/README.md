# 🌸 Iris Flower Classification System

An end-to-end Machine Learning project that classifies Iris flowers into one of three species based on their sepal and petal measurements.

This project was developed as part of the **CodSoft Data Science Internship** and demonstrates the complete machine learning workflow, from exploratory data analysis to desktop application deployment.

---

# 📌 Project Overview

The objective of this project is to build a supervised machine learning classification model capable of identifying Iris flower species using four flower measurements.

The project follows a complete data science pipeline including:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Selection
- Data Preprocessing
- Feature Scaling
- Model Building
- Model Comparison
- Hyperparameter Tuning using GridSearchCV
- Model Evaluation
- Desktop GUI Development

---

# 🌼 Dataset Information

**Dataset Name:** Iris Flower Dataset

**Features**

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

**Target Variable**

- Setosa
- Versicolor
- Virginica

Dataset Size:

- 150 samples
- 4 numerical features
- 3 flower species

---

# 📊 Exploratory Data Analysis

The following visualizations were performed:

- Species Distribution
- Feature Histograms
- Box Plots
- Violin Plots
- Pair Plot
- Correlation Heatmap

These visualizations helped understand the dataset, identify class separation, and analyze relationships between flower measurements.

---

# ⚙️ Machine Learning Models

The following algorithms were trained and evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors
- Support Vector Machine (SVM)

Model comparison was performed using:

- Accuracy
- Precision
- Recall
- F1 Score

---

# 🚀 Hyperparameter Optimization

GridSearchCV was applied to optimize the Random Forest classifier.

### Best Parameters

```python
{
    'max_depth': 5,
    'min_samples_leaf': 2,
    'min_samples_split': 2,
    'n_estimators': 150
}
```

### Best Cross Validation Accuracy

```
95.69%
```

---

# 📈 Final Model Performance

| Metric | Score |
|---------|-------|
| Accuracy | 96.67% |
| Precision | 96.97% |
| Recall | 96.67% |
| F1 Score | 96.67% |

---

# 🖥 Desktop Application

A desktop application was developed using **Python Tkinter**.

The GUI allows users to:

- Enter flower measurements
- Predict Iris species instantly
- Display prediction results through the trained machine learning model

---

# 📂 Project Structure

```
Iris_Flower_Classification
│
├── Data
│   └── IRIS.csv
│
├── Iris_Flower_Analysis.ipynb
├── app.py
├── best_iris_model.pkl
├── scaler.pkl
├── label_encoder.pkl
├── feature_columns.pkl
├── README.md
└── requirements.txt
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Tkinter
- Pickle

---

# 📷 Screenshots

Add screenshots of:

- Exploratory Data Analysis
- Model Comparison
- Confusion Matrix
- Desktop GUI

---

# 🎯 Future Improvements

- Add probability scores for each predicted species.
- Deploy as a web application using Flask or Streamlit.
- Add interactive visualizations.
- Support batch predictions from CSV files.

---

# 👨‍💻 Author

**Anish Kashyap**

Developed as part of the **CodSoft Data Science Internship**.