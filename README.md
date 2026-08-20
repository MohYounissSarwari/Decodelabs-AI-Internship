# DecodeLabs AI Internship Program

## Artificial Intelligence Internship

**Program:** DecodeLabs AI Internship  
**Mode:** Online / Remote  
**Batch Duration:** 1 August - 30 August  
**Duration:** 1 Month  
**Author:** Mohammad Youniss Sarwari

---

## About the Internship

This repository contains the work completed during the DecodeLabs
Artificial Intelligence Internship Program.

The internship was conducted online/remotely and focused on developing practical AI and Python programming skills through project-based tasks.

Three tasks were completed during the internship:

- Task 1 - Rule-Based AI Chatbot
- Task 2 - Data Classification Using AI
- Task 3 - AI Recommendation Logic

Each task has its own folder and a detailed `README.md` file containing information about its implementation, requirements, and execution.

---

# Task 1 - Rule-Based AI Chatbot

## Description

Task 1 is a simple Rule-Based AI Chatbot developed using Python.

The chatbot accepts predefined user inputs and responds using explicit `if`, `elif`, and `else` rules.

## Main Features

- Handles greetings
- Responds to predefined questions
- Provides the current date
- Provides the current time
- Provides a help command
- Handles unknown commands
- Handles thank-you messages
- Runs continuously using a `while` loop
- Supports `bye` and `exit` commands

## Main Concepts

- Conditional statements
- Control flow
- Decision-making logic
- Loops
- Basic AI concepts
- User input handling

## Technology

- Python

## Dataset

Task 1 does not require a dataset or machine learning model.
The chatbot uses predefined rules written directly in Python.

For complete details, see the `README.md` inside the Task 1 folder.

---

# Task 2 - Data Classification Using AI

## Description

Task 2 implements a supervised machine learning classification
system using the dataset provided for the task.

The system uses selected numerical features to predict the
`Quantity` class.

## Dataset

The dataset used for Task 2 is:


Dataset for Data Analytics.xlsx


The dataset is included inside the **Task 2** folder along with
the Python implementation.

## Main Features

* Dataset loading and exploration
* Feature selection
* Data preprocessing
* StandardScaler normalization
* Train/test splitting
* K-Nearest Neighbors classification
* Model prediction
* Confusion matrix
* Classification report
* Accuracy evaluation

## Selected Features

* UnitPrice
* TotalPrice

## Target

*Quantity

The target variable contains five classes:

1
2
3
4
5

## Machine Learning Model

**Algorithm:** K-Nearest Neighbors (KNN)

**K Value:** 5

## Train/Test Split


Training: 80%
Testing: 20%


## Result

The final model achieved:


Accuracy: 99.17%
Correct Predictions: 238 / 240


## Important Observation

`TotalPrice` has a direct mathematical relationship with
`Quantity` and `UnitPrice` in the provided dataset.

Therefore, the very high accuracy should be interpreted in the
context of this particular dataset and does not necessarily
represent the expected performance on an unrelated real-world
dataset.

## Technologies

* Python
* Pandas
* Scikit-learn
* Excel dataset
* K-Nearest Neighbors (KNN)

For complete details, see the `README.md` inside the Task 2 folder.

---

# Task 3 - AI Recommendation Logic

## Description

Task 3 implements a simple AI recommendation system that
recommends career paths based on user-provided skills and
interests.

The system compares the user's preferences with the skills
associated with different job roles and produces ranked
recommendations.

## Dataset

Task 3 uses a recommendation dataset containing job roles and
their associated skills.

The dataset is included inside the **Task 3** folder and is used
by the recommendation system.

## Main Features

* Accepts at least three skills or interests
* Processes user preferences
* TF-IDF vectorization
* Cosine similarity calculation
* Similarity scoring
* Ranking of career paths
* Top-3 recommendations
* Cold-start/no-match handling

## Recommendation Approach

The system uses a content-based recommendation approach.

The user's skills and interests are compared with the skills
associated with available job roles.

The similarity scores are then used to rank the career
recommendations.

## Example

For the input:


Python, SQL, Excel
```

the system recommended:

1. Data Analyst
2. Business Analyst
3. Python Developer
```

For the input:

AWS, Docker, Kubernetes
```

the system recommended:


1. Cloud Engineer
2. DevOps Engineer
3. Backend Developer
```

The system also handles situations where none of the entered
skills are found in the recommendation dataset.

## Technologies

* Python
* Pandas
* Scikit-learn
* TF-IDF
* Cosine Similarity
* Recommendation dataset

For complete details, see the `README.md` inside the Task 3 folder.

---

# Skills Demonstrated

The three tasks provided practical experience with:

* Python programming
* Control flow
* Conditional logic
* User input handling
* Data processing
* Feature selection
* Data preprocessing
* Supervised machine learning
* Classification
* Model evaluation
* Confusion matrices
* Recommendation systems
* TF-IDF vectorization
* Cosine similarity
* Ranking and filtering
* Basic AI concepts

---

# Internship Progression

The three tasks demonstrate a progression from basic
rule-based decision-making to machine learning and
recommendation systems.


Task 1
Rule-Based AI Chatbot
        |
        v
Task 2
Machine Learning Classification
        |
        v
Task 3
AI Recommendation System
```

Together, the tasks demonstrate the practical application of
different AI concepts using Python.

---

# Project Structure

Decodelabs - AI Internship/
│
├── README.md
│
├── Task 1/
│   ├── chatbot.py
│   └── README.md
│
├── Task 2/
│   ├── classification.py
│   ├── Dataset for Data Analytics.xlsx
│   └── README.md
│
└── Task 3/
    ├── recommendation.py
    ├── recommendation_items.csv
    └── README.md
```

Each task folder contains the files required for that task,
including the dataset used where applicable.

### Task 1

Task 1 does not require a dataset. It contains the Python
chatbot implementation and its documentation.

### Task 2

Task 2 includes the dataset:


Dataset for Data Analytics.xlsx
```

The dataset is stored inside the Task 2 folder and is used by
`classification.py`.

### Task 3

Task 3 includes the recommendation dataset:

recommendation_items.csv
```

The dataset is stored inside the Task 3 folder and is used by
`recommendation.py`.

Keeping the datasets inside their respective task folders makes
each task self-contained and easier to run and review.

---

# How to Run

Each task can be run independently.

Open Command Prompt and navigate to the required task folder.

## Task 1


cd "Task 1"
py chatbot.py

## Task 2

cd "Task 2"
py classification.py

The file:


Dataset for Data Analytics.xlsx


must remain inside the Task 2 folder so that the Python program
can access the dataset.

## Task 3


cd "Task 3"
py recommendation.py

The recommendation dataset must remain inside the Task 3 folder
so that the Python program can access it.

Refer to the individual `README.md` files inside each task folder
for complete setup and execution instructions.

---

# Internship Information

**Organization:** DecodeLabs
**Program:** Artificial Intelligence Internship
**Mode:** Online / Remote
**Batch:** 1 August - 30 August
**Duration:** 1 Month

---

# Author

**Mohammad Youniss Sarwari**

DecodeLabs AI Internship Program

---

## Note

This README provides a general overview of the three internship
tasks.

Detailed documentation, implementation information, datasets, and
execution instructions are available in the individual task
folders.

Each task is maintained separately with its own `README.md` file
and required dataset where applicable.

---

