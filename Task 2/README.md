# AI Internship - Project 2 (Week 2)
## Data Classification Using AI

### Overview

This project demonstrates a basic supervised machine learning
classification workflow using a provided order dataset.

The project includes:
- Dataset loading and exploration
- Feature selection
- Data preprocessing
- Training/testing split
- K-Nearest Neighbors classification
- Model prediction
- Model evaluation

### Dataset

The dataset contains:

- 1,200 records
- 14 columns

### Features

The following features were selected:

- UnitPrice
- TotalPrice

### Target

The target variable is:

- Quantity

The Quantity variable contains five classes:

1
2
3
4
5

### Preprocessing

The numerical features were standardized using:

StandardScaler

### Train/Test Split

The dataset was divided into:

- 80% Training: 960 samples
- 20% Testing: 240 samples

A random state of 42 was used, and stratified splitting was applied
to maintain the class distribution.

### Classification Algorithm

The classification algorithm used is:

K-Nearest Neighbors (KNN)

K value:

5

### Results

The model achieved:

- Correct predictions: 238 / 240
- Accuracy: 99.17%

### Confusion Matrix

Rows represent actual Quantity values and columns represent
predicted Quantity values.

    [[51, 0, 0, 0, 0],
     [0, 48, 0, 0, 0],
     [0, 0, 48, 0, 0],
     [0, 0, 0, 49, 1],
     [0, 0, 0, 1, 42]]

### Classification Report

| Quantity | Precision | Recall | F1-Score |
|----------|-----------|--------|----------|
| 1        | 1.00      | 1.00   | 1.00     |
| 2        | 1.00      | 1.00   | 1.00     |
| 3        | 1.00      | 1.00   | 1.00     |
| 4        | 0.98      | 0.98   | 0.98     |
| 5        | 0.98      | 0.98   | 0.98     |

Overall accuracy: 99.17%

### Important Observation

TotalPrice has a direct mathematical relationship with Quantity
and UnitPrice in this dataset.

Therefore, the very high accuracy should be interpreted in the
context of this dataset. The result does not necessarily mean
that KNN would achieve 99.17% accuracy on an unrelated real-world
dataset.

### How to Run

Make sure Python and the required libraries are installed.

Open the Task 2 folder in Command Prompt and run:

    py classification.py

The Excel dataset must be in the same folder as classification.py.

### Technologies Used

- Python
- Pandas
- Scikit-learn
- Excel dataset
- K-Nearest Neighbors (KNN)

## Author 
Mohammad Youniss Sarwari