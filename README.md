# 🎮 Game Success Analytics

A machine learning project that analyzes Steam game metadata to identify factors influencing commercial and critical success, and predicts the potential success of upcoming games using pre-release metadata. 

This is the dataset used to train the AI: https://www.kaggle.com/datasets/fronkongames/steam-games-dataset

Rather than being a notebook-based project, this repository is developed as a modular Python application following software engineering best practices, with a trained ML pipeline exposed through a REST API using FastAPI.

You can test the build on Render here: https://game-success-analytics.onrender.com/#/default/post_game_data_predict__post

Note: Since it's a free plan on Render, the server spins down after some time, so your first attempt might take a moment before yielding results.

---

## 📖 Project Overview

The gaming industry generates enormous amounts of data, including ratings, reviews, genres, categories, tags, pricing, release dates, and player engagement metrics.

The objective of this project is to analyze historical Steam game data, engineer meaningful features, and build machine learning models capable of predicting a game's potential success.

The project focuses on two prediction objectives:

- **Commercial Success:** Predict the estimated number of Steam owners for a game.
- **Critical Reception:** Predict a conservative review-sentiment score using the Wilson Lower Bound.

The models are designed around a pre-release prediction scenario, using features that could reasonably be known before or around a game's launch.

The project emphasizes:

- Clean software architecture
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Machine Learning model development and comparison
- Feature importance analysis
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

### 🔄 Sprint 6 — Model Packaging & Release Preparation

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
| Model Packaging & Release Preparation | ✅ Complete |

---

## 🤖 Model Evaluation

Two regression models were investigated:

- Random Forest Regressor
- XGBoost Regressor

XGBoost was selected for both prediction objectives based on its overall evaluation performance. It achieved slightly better R², MAE and RMSE scores than Random Forest on the held-out test set.

The evaluation metrics are calculated on the log1p-transformed target values:

- **Commercial Success:** log1p-transformed average estimated Steam ownership.
- **Critical Reception:** log1p-transformed Wilson lower bound derived from positive and negative review counts.

The Wilson lower bound provides a conservative estimate of review sentiment, rather than simply reporting Steam's raw positive-review percentage.

**Note:** MAE and RMSE are reported on the transformed target scale, not the original number-of-owners or percentage scale.

### Scores

| Target     | Model         | R2    | MAE   | RMSE  |
|------------|---------------|-------|-------|-------|
| Commercial | Random Forest | 0.750 | 1.020 | 1.925 |
| Commercial | XGBoost       | 0.772 | 1.019 | 1.862 |
|            |               |       |       |       |
| Critical   | Random Forest | 0.727 | 0.082 | 0.127 |
| Critical   | XGBoost       | 0.746 | 0.079 | 0.122 |

---

## 🌐 Inference API

The trained models are exposed through a REST API built using FastAPI.

The API accepts game metadata in JSON format and returns predictions for both commercial success and critical reception.

Example game metadata JSON:

```json
{
    "price": 39.99,
    "release_date": "2017-07-27",
    "genres": ["Action"],
    "categories": ["Single-player", "Multi-player", "PvP"],
    "tags": ["FPS", "Singleplayer", "Multiplayer", "Shooter"],
    "supported_languages": ["English", "French"]
}
```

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

## 🚀 Getting Started

### Prerequisites

- Python 3.13
- Git
- A virtual environment

### 1. Clone the Repository

```powershell
git clone https://github.com/the-metalmilitia/game-success-analytics.git
cd game-success-analytics
```

### 2. Set Up the Environment

While you are in the project root folder, create and activate a virtual environment, then install the project dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Run a Local Prediction

The project supports running predictions directly through the terminal. The models and the encoders have been included in the repository for the same.

The `data/input.json` file contains sample game metadata used as input for the prediction pipeline. Update this file with the metadata of the game you want to evaluate.

Run the following commands:

```powershell
cd src
python main.py --mode predict --input '..\data\input.json'
```

The application will output predictions for:

- Commercial Success — estimated number of Steam owners.
- Critical Reception — predicted Wilson Lower Bound score.

### 4. Run the REST API

The trained models and preprocessing artifacts are used by a FastAPI application to expose predictions through a REST API.

From the project root, activate the virtual environment if necessary, then run:

```powershell
cd src
uvicorn restimplementation:app --reload
```

Once the server starts, open the following URL in your browser:

http://127.0.0.1:8000/docs

This opens the interactive Swagger UI, where you can submit game metadata through the prediction endpoint and view the model's output.

### 5. Model and Data Requirements

The prediction pipeline requires the trained model files and preprocessing artifacts generated during model development.

The training pipeline also requires the Steam Games dataset, which can be obtained from [Kaggle](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset).

Refer to the repository's project structure for the expected locations of the dataset and model artifacts.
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
