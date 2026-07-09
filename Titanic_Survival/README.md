# 🚢 Titanic Survival Prediction System

An end-to-end Machine Learning project that predicts whether a passenger aboard the Titanic would survive based on demographic and travel-related information.

This project was developed as part of the **CodSoft Data Science Internship** and demonstrates the complete machine learning workflow, from data preprocessing to desktop application deployment.

---

## 📌 Project Overview

The objective of this project is to build a supervised machine learning model capable of predicting passenger survival using historical Titanic passenger data.

The project follows a complete data science pipeline including:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Preprocessing
- Model Training
- Hyperparameter Tuning
- Model Evaluation
- Desktop GUI Deployment

---

## 📂 Project Structure

```
Titanic_Survival/
│
├── Data/
│   └── Titanic-Dataset.csv
│
├── Titanic_Analysis.ipynb
├── app.py
├── best_titanic_model.pkl
├── scaler.pkl
├── feature_columns.pkl
├── label_encoders.pkl
├── requirements.txt
└── README.md
```

---

## 📊 Exploratory Data Analysis

The notebook includes detailed exploratory analysis covering:

- Survival Distribution
- Survival by Gender
- Survival by Passenger Class
- Passenger Class by Gender
- Age Distribution
- Age vs Survival
- Fare Distribution
- Fare vs Survival
- Embarked vs Survival
- Family Size Analysis
- IsAlone Analysis
- Correlation Heatmap

Professional observations are included throughout the notebook to explain the reasoning behind each step.

---

## ⚙️ Feature Engineering

The following features were created:

- FamilySize
- IsAlone
- Title Extraction

These engineered features improved the predictive capability of the machine learning models.

---

## 🤖 Machine Learning Models

The following classification algorithms were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors
- Support Vector Machine (SVM)

Hyperparameter tuning was performed using **GridSearchCV** to optimize model performance.

---

## 📈 Model Performance

### Final Model

**Support Vector Machine (SVM)**

| Metric | Score |
|--------|-------|
| Accuracy | **83.24%** |
| Precision | **80.00%** |
| Recall | **75.36%** |
| F1 Score | **77.61%** |
| ROC-AUC | **0.858** |

---

## 🖥 Desktop Application

A desktop application was developed using **Tkinter**.

Features include:

- Passenger information input
- Automatic feature engineering
- Real-time survival prediction
- Professional graphical interface

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Tkinter
- Pickle

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Launch the desktop application

```bash
python app.py
```

---

## 📚 Dataset

Titanic passenger dataset containing demographic and travel information used for binary classification.

---

## 👨‍💻 Author

**Anish Kashyap**

Developed as part of the **CodSoft Data Science Internship**.