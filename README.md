# 🎮 Game Success Analytics

A Machine Learning project that analyzes Steam game metadata to identify factors influencing commercial and critical success, and predicts the potential success of upcoming games. (https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)

Rather than being a notebook-based project, this repository is developed as a modular Python application following software engineering best practices, with a trained ML pipeline exposed through a REST API using FastAPI.

---

## 📖 Project Overview

The gaming industry generates enormous amounts of data, including ratings, reviews, genres, categories, tags, pricing, release dates, and player engagement metrics.

The objective of this project is to analyze historical Steam game data, engineer meaningful features, and build machine learning models capable of predicting a game's potential success.

The project focuses on two prediction objectives:

- **Commercial Success:** Predict the estimated number of Steam owners for a game.
- **Critical Reception:** Predict the game's review score using the Wilson Lower Bound, providing a conservative estimate of review sentiment.

The models are designed around a pre-release prediction scenario, using features that could reasonably be known before or around a game's launch.

The project emphasizes:

- Clean software architecture
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Machine Learning model development and comparison
- Feature importance and model interpretability
- Model serialization and reproducible inference
- REST API deployment using FastAPI

---

## 🎯 Project Goals

- Understand the characteristics of successful Steam games.
- Identify features that influence commercial and critical success.
- Build reproducible machine learning pipelines.
- Compare different regression algorithms and select suitable models.
- Expose trained models through a REST API.
- Follow software engineering practices while developing an end-to-end ML application.

---

## 🛠️ Tech Stack

### Programming

- Python 3.13

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- FastAPI
- Uvicorn

### Tools

- Git
- GitHub
- Visual Studio Code

---

## 🚀 Development Roadmap

### ✅ Sprint 1 — Project Setup

- Modular project structure
- Configuration management
- CSV data loader
- Dataset profiling
- Initial project architecture

### ✅ Sprint 2 — Exploratory Data Analysis

- Numerical analysis
- Missing value analysis
- Duplicate analysis
- Correlation analysis
- Categorical feature exploration
- Data visualizations
- EDA report generation

### ✅ Sprint 3 — Data Preprocessing

- Handle missing values
- Remove invalid records
- Data type standardization
- Identify and prevent data leakage
- Export cleaned dataset
- Document preprocessing decisions

### ✅ Sprint 4 — Feature Engineering

- Release date feature extraction
- Price categorization
- Genre, category and tag encoding
- Supported language counts
- Feature selection and importance investigation
- Feature generation and artifact persistence

### ✅ Sprint 5 — Machine Learning

- Random Forest baseline
- XGBoost model development
- Model comparison
- Hyperparameter tuning
- Training, validation and test splits
- Regression evaluation using R², MAE and RMSE
- Permutation feature importance
- Final model selection

### 🔄 Sprint 6 — Model Packaging & Deployment

- Model serialization using Joblib
- Persist preprocessing artifacts and feature schema
- Reproducible inference pipeline
- FastAPI REST API
- Prediction endpoint
- API validation and testing
- Documentation and final cleanup

---

## 📊 Current Progress

| Sprint | Status |
|---|---|
| Project Setup | ✅ Complete |
| Exploratory Data Analysis | ✅ Complete |
| Data Preprocessing | ✅ Complete |
| Feature Engineering | ✅ Complete |
| Machine Learning | ✅ Complete |
| Model Packaging & Deployment | 🔄 Finalisation |

---

## 🤖 Model Evaluation

Two regression models were investigated:

- Random Forest Regressor
- XGBoost Regressor

XGBoost was selected for both prediction objectives based on the evaluation results.

The models are evaluated independently for commercial success and critical reception using:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

### Scores

- Commercial Success RF R2: 0.750
- Critical Success RF R2: 0.727

- Commercial Success XGBoost R2: 0.772
- Critical Success XGBoost R2: 0.746
----------

- Commercial Success RF MAE: 1.020
- Critical Success RF MAE: 0.082

- Commercial Success XGBoost MAE: 1.019
- Critical Success XGBoost MAE: 0.079
----------

- Commercial Success RF RMSE: 1.925
- Critical Success RF RMSE: 0.127

- Commercial Success XGBoost RMSE: 1.862
- Critical Success XGBoost RMSE: 0.122

---

## 🌐 Inference API

The trained models are exposed through a REST API built using FastAPI.

The API accepts game metadata in JSON format and returns predictions for both commercial success and critical reception.

Example prediction response:

```json
{
  "estimated owners": 11598.35,
  "critical acclaim(%)": 43.99
}
```

The model internally uses logarithmic target transformations to handle skewed distributions. Predictions are converted back to their original scales before being returned by the API.

Interactive API documentation is available through FastAPI's Swagger UI at `/docs`.

---

## 🎓 Learning Objectives

This project was developed to strengthen practical skills in:

- Software Engineering
- Machine Learning
- Data Analysis
- Data Visualization
- Feature Engineering
- Regression Modelling
- Model Evaluation
- Model Deployment

The focus is on building an end-to-end machine learning application rather than relying solely on notebook-based experimentation.

---

## 📌 Limitations and Future Improvements

- The dataset is limited to PC games available on Steam.
- Predictions are based on historical data and cannot account for every external factor influencing a game's success.
- Commercial predictions represent estimated Steam ownership, not actual sales or revenue.
- Critical reception predictions use a Wilson Lower Bound score rather than Steam's raw positive-review percentage.

Potential future improvements:

- Automated testing and CI/CD
- Docker support
- Cloud deployment
- Experiment tracking
- Additional model interpretability techniques
- Interactive prediction dashboard

---

## 👨‍💻 Author

**Shashank Sharma**

Game Programmer | Machine Learning Enthusiast

GitHub: https://github.com/the-metalmilitia

Portfolio: https://the-metalmilitia.github.io/online-cv/
