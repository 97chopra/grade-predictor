#  Student Grade Predictor

A machine learning web application that predicts a student's final grade 
based on their academic history and personal background.

## 🌐 Live Demo
> Run locally with `py -m streamlit run app/app.py`

## 📊 Project Overview
This project applies supervised machine learning to predict final grades 
(G3) for secondary school students using the UCI Student Performance dataset.

Two prediction models were built and compared:
- **With G1/G2** — for mid-year grade intervention (R² = 0.93)
- **Without G1/G2** — for enrollment-time prediction (R² = 0.21)

## 🔍 Key Findings
- G2 (Period 2 grade) is the strongest single predictor (correlation: 0.90)
- Past failures negatively impact final grade (correlation: -0.36)
- Student background features alone are weak predictors (R² drops to 0.21)
- Random Forest outperforms Linear Regression on this dataset

## 🛠️ Tech Stack
- **Python** — core language
- **Pandas & NumPy** — data processing
- **Matplotlib & Seaborn** — data visualisation
- **Scikit-learn** — ML models
- **Streamlit** — web application
- **Joblib** — model persistence

## 📁 Project Structure
Grade-predictor/
├── app/
│   └── app.py              # Streamlit web app
├── data/
│   └── student-mat.csv     # Dataset
├── models/
│   └── grade_predictor_model.pkl
├── notebooks/
│   ├── 01_eda.ipynb        # Exploratory Data Analysis
│   └── 02_model.ipynb      # Model Training & Evaluation
└── README.md
## 📈 Model Results

| Model | R² | MAE |
|---|---|---|
| Linear Regression (with G1/G2) | 0.92 | 0.67 |
| Random Forest (with G1/G2) | 0.93 | 0.59 |
| Linear Regression (without G1/G2) | 0.20 | 2.32 |
| Random Forest (without G1/G2) | 0.21 | 2.25 |

## 🚀 How to Run
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `py -m streamlit run app/app.py`

## 📦 Dataset
[UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
## 👩‍💻 Author

**Aarti**
Final Year Student — Software Programming and Data in AI

- 🐙 GitHub: [@aarti](https://github.com/aarti)
- 💼 LinkedIn:[@AartiChopra] https://www.linkedin.com/in/aarti-chopra/

---
*Built as part of my final year portfolio to demonstrate 
end-to-end machine learning project skills.*