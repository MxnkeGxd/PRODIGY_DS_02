# PRODIGY_DS_02

## Task 02 – Data Cleaning and Exploratory Data Analysis (EDA)

### 📌 Objective

The objective of this task is to perform **Data Cleaning** and **Exploratory Data Analysis (EDA)** on the Titanic dataset. The project focuses on cleaning missing data, exploring relationships between variables, and identifying meaningful patterns using data visualization.

---

## 📂 Dataset

* **Dataset:** Titanic Dataset
* **Source:** Kaggle / Prodigy InfoTech Sample Dataset

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## 🧹 Data Cleaning

The following preprocessing steps were performed:

* Loaded the Titanic dataset using Pandas.
* Checked the dataset structure and data types.
* Identified missing values.
* Filled missing values in the **Age** column using the median.
* Filled missing values in the **Embarked** column using the mode.
* Removed the **Cabin** column due to a large number of missing values.

---

## 📊 Exploratory Data Analysis

The following visualizations were created:

1. Survival Distribution
2. Survival by Gender
3. Survival by Passenger Class
4. Age Distribution
5. Correlation Heatmap

These visualizations helped understand passenger demographics and the factors influencing survival.

---

## 📈 Key Insights

* Female passengers had a significantly higher survival rate than male passengers.
* First-class passengers had better chances of survival than passengers in lower classes.
* Most passengers were between **20 and 40 years** of age.
* Passenger fare showed a positive relationship with survival.
* Passenger class and fare were important factors affecting survival.

---

## 📁 Project Structure

```
PRODIGY_DS_02/
│
├── train.csv
├── task2.py
├── requirements.txt
├── README.md
├── survival_distribution.png
├── survival_by_gender.png
├── survival_by_class.png
├── age_distribution.png
└── correlation_heatmap.png
```

---

## ▶️ How to Run

1. Clone this repository.

2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Python script:

```bash
python task2.py
```

---

## 🎯 Outcome

Successfully performed data cleaning and exploratory data analysis on the Titanic dataset and generated meaningful visualizations to understand passenger survival patterns.

---

### Internship

This project was completed as part of the **Prodigy InfoTech Data Science Internship**.
