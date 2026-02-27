# Titanic Survival Prediction Web Application

## Overview

This project is a Machine Learning based web application that predicts whether a passenger survived the Titanic disaster. The system uses a Logistic Regression Machine Learning model trained on the Titanic dataset.

Users can enter passenger details through a web interface and the application predicts survival in real time.

This project follows the CRISP-DM Machine Learning development process and uses a professional Cookiecutter Data Science project structure.

---

## Objectives

The main objectives of this project are:

- Build a Machine Learning model for survival prediction
- Perform data preprocessing and feature engineering
- Create a professional ML project structure
- Develop a web application using Flask
- Display predictions through a web interface
- Save trained model
- Prepare project for deployment

---

## Technologies Used

### Programming Language

Python 3.10+

---

### Machine Learning Libraries

**Scikit-learn**

Used for:

- Logistic Regression Model
- Model training
- Model testing
- Accuracy calculation

---

**Pandas**

Used for:

- Loading dataset
- Data cleaning
- Data manipulation
- Handling missing values

---

**NumPy**

Used for:

- Numerical operations
- Array processing

---

### Web Development

**Flask**

Used for:

- Creating web server
- Handling user input
- Sending data to ML model
- Displaying prediction results

---

### Model Storage

**Joblib**

Used for:

- Saving trained Machine Learning model
- Loading model

---

### Project Configuration

**python-dotenv**

Used for:

- Loading environment variables
- Managing project configuration

---

### Logging System

**Loguru**

Used for:

- Logging messages
- Tracking program execution

---

### Frontend Technologies

HTML

Used for:

- Web page structure
- Input forms

CSS

Used for:

- Styling web interface
- Professional UI design

---

## Machine Learning Model

### Algorithm Used

Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm used for classification problems.

This algorithm predicts whether a passenger survived or not.

---

### Input Features

The model uses the following input features:

1. Passenger Class (Pclass)

Values:

- 1 = First Class
- 2 = Second Class
- 3 = Third Class

Higher class passengers had higher survival chances.

---

2. Sex

Values:

- 0 = Male
- 1 = Female

Female passengers had higher survival rates.

---

3. Age

Passenger age in years.

Children had higher survival chances.

---

4. Fare

Ticket price paid by passenger.

Fare is measured in British Pounds (£).

Higher fare usually indicates higher class passengers.

---

### Output

The model predicts:

- Survived
- Not Survived

---

## Dataset Information

Dataset Name:

Titanic Dataset

Total Records:

891 passengers

Important Columns:

- PassengerId
- Pclass
- Sex
- Age
- Fare
- Survived

Target Variable:

Survived

Values:

- 0 = Not Survived
- 1 = Survived

---

## Data Preprocessing

The following preprocessing steps were applied:

### Feature Selection

Selected columns:

- Pclass
- Sex
- Age
- Fare
- Survived

---

### Handling Missing Values

Missing Age values replaced with mean age.

Example:

Age = NaN → Age = Average Age

---

### Encoding Categorical Data

Sex column converted into numeric values.

Male → 0  
Female → 1

Machine Learning models require numerical data.

---

## Model Training

Steps:

1 Load dataset

2 Preprocess dataset

3 Split dataset

- 80% Training Data
- 20% Testing Data

4 Train Logistic Regression Model

5 Test Model

6 Calculate Accuracy

---

## Model Accuracy

Model Accuracy:

Approximately 75% – 85%

Typical Accuracy:

~80%

---

## Web Application

The web application allows users to enter passenger details.

Input Fields:

- Passenger Class
- Sex
- Age
- Fare

After clicking Predict button the Machine Learning model predicts survival.

---

## How To Run Project

python app.py


Open browser:


http://127.0.0.1:5000


---

## Example Inputs

Example 1

Passenger Class = 1  
Sex = Female  
Age = 30  
Fare = 80

Prediction:

Survived

---

Example 2

Passenger Class = 3  
Sex = Male  
Age = 22  
Fare = 7

Prediction:

Not Survived

---

## Machine Learning Process

This project follows CRISP-DM process.

### 1 Business Understanding

Goal:

Predict Titanic passenger survival.

---

### 2 Data Understanding

Dataset analyzed and features studied.

---

### 3 Data Preparation

- Missing values handled
- Features selected
- Data cleaned

---

### 4 Modeling

Logistic Regression model trained.

---

### 5 Evaluation

Model accuracy calculated.

---

### 6 Deployment

Flask web application created.

---

## Future Improvements

Possible improvements:

- Random Forest Model
- Neural Networks
- Deep Learning
- Online Deployment
- Better UI
- Probability Prediction

---

## Author

Yashashwi Singh

---


## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         titanic_ml_project and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── titanic_ml_project   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes titanic_ml_project a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    ├── dataset.py              <- Scripts to download or generate data
    │
    ├── features.py             <- Code to create features for modeling
    │
    ├── modeling                
    │   ├── __init__.py 
    │   ├── predict.py          <- Code to run model inference with trained models          
    │   └── train.py            <- Code to train models
    │
    └── plots.py                <- Code to create visualizations
```

--------

