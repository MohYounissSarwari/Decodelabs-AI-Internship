
# Decodelabs - AI Internship - Project 3

## AI Tech Stack Recommender

### Author

**Mohammad Youniss Sarwari**

---

## 1. Project Overview

This project implements a simple content-based recommendation
system that recommends suitable career paths based on a user's
skills and interests.

The system compares the user's entered skills with the skills
associated with different technology-related career paths.

The recommendation process uses:

- TF-IDF Vectorization
- Cosine Similarity
- Similarity Score Ranking
- Top-3 Filtering
- Cold-Start / No-Match Handling

---

## 2. Project Objective

The objective of this project is to build a basic recommendation
engine that accepts user preferences and recommends the most
similar career paths.

The system follows this pipeline:

User Input
↓
TF-IDF Vectorization
↓
Cosine Similarity
↓
Similarity Scoring
↓
Sorting
↓
Top-3 Recommendations

---

## 3. Recommendation Approach

This project uses a **Content-Based Filtering** approach.

Instead of comparing different users, the system compares the
user's skills and interests with the skill descriptions of
available career paths.

Career paths with higher similarity to the user's preferences
receive higher recommendation scores.

---

## 4. Dataset

A custom recommendation dataset named:

`recommendation_items.csv`

was created for this project.

The dataset contains:

- 20 technology-related career paths
- Career role names
- Skills associated with each career path

### Dataset Columns

| Column | Description |
|---|---|
| Role | Name of the career path |
| Skills | Skills associated with the career path |

### Example

| Role | Skills |
|---|---|
| Python Developer | Python, Django, Flask, SQL, Git, APIs, REST |
| Data Analyst | Python, SQL, Excel, Statistics, Pandas |
| Cloud Engineer | AWS, Azure, Cloud, Docker, Kubernetes |
| DevOps Engineer | Docker, Kubernetes, Linux, AWS, CI/CD |

---

## 5. User Input

The system requires the user to enter at least **3 skills or
interests**.

Example:

```text
Python, Machine Learning, Statistics
````

The entered skills are separated by commas and processed by the
program.

---

## 6. TF-IDF Vectorization

TF-IDF (Term Frequency-Inverse Document Frequency) is used to
convert the text-based skill descriptions into numerical vectors.

The TF-IDF vectorizer is fitted on the career-path skill
descriptions.

The user's skills are then transformed using the same vocabulary.

This allows the user's preferences and career paths to be
represented in the same feature space.

---

## 7. Cosine Similarity

Cosine Similarity is used to measure how similar the user's skill
vector is to each career-path vector.

A higher similarity score means that the career path has a stronger
match with the user's entered skills.

The system calculates a similarity score for every career path.

---

## 8. Ranking

After calculating the similarity scores, all career paths are
sorted from the highest similarity score to the lowest.

Example:

```text
Data Scientist: 0.5416
AI Engineer: 0.4525
Machine Learning Engineer: 0.3919
Data Analyst: 0.2686
```

---

## 9. Top-3 Recommendations

After ranking all career paths, the system selects the top three
highest-scoring recommendations.

For example, when the user enters:

```text
Python, Machine Learning, Statistics
```

the system produced:

```text
1. Data Scientist
2. AI Engineer
3. Machine Learning Engineer
```

---

## 10. Cold-Start / No-Match Handling

The system also handles cases where none of the user's entered
skills are available in the recommendation dataset.

For example:

```text
Cooking, Photography, Gardening
```

produces:

```text
NO MATCH FOUND
```

The system does not generate meaningless recommendations with
zero similarity scores.

Instead, it asks the user to try technology-related skills.

---

## 11. Example Test

### Test Input

```text
AWS, Docker, Kubernetes
```

### Result

```text
1. Cloud Engineer
   Match Score: 61.55%

2. DevOps Engineer
   Match Score: 53.02%

3. Backend Developer
   Match Score: 16.64%
```

This demonstrates that the recommendation results change based on
the user's interests.

---

## 12. Project Pipeline

The complete recommendation pipeline is:

```text
1. User Input
       ↓
2. Input Validation
       ↓
3. TF-IDF Vectorization
       ↓
4. Cold-Start Check
       ↓
5. Cosine Similarity
       ↓
6. Similarity Scoring
       ↓
7. Sorting
       ↓
8. Top-3 Filtering
       ↓
9. Display Recommendations
```

---

## 13. Technologies Used

* Python
* Pandas
* Scikit-learn
* TF-IDF
* Cosine Similarity
* Content-Based Filtering
* CSV Dataset

---

## 14. Required Libraries

The project uses the following Python libraries:

```text
pandas
scikit-learn
```

If they are not installed, run:

```bash
py -m pip install pandas scikit-learn
```

---

## 15. Project Structure

The final project folder contains:

```text
Task 3/
│
├── recommendation.py
├── recommendation_items.csv
└── README.md
```

### Files

**recommendation.py**

Contains the complete recommendation system.

**recommendation_items.csv**

Contains the career paths and their associated skills.

**README.md**

Contains project documentation, methodology, results, and
instructions.

---

## 16. How to Run

Open Command Prompt in the Task 3 folder.

Example:

```bash
cd "C:\Users\dell\Desktop\Decodelabs - AI Internship\Task 3"
```

Then run:

```bash
py recommendation.py
```

The program will ask:

```text
Enter your skills/interests separated by commas:
```

Enter at least three skills.

Example:

```text
Python, Machine Learning, Statistics
```

The program will then display the Top-3 recommended career
paths.

---

## 17. Conclusion

This project successfully implements a basic content-based
recommendation system.

The system accepts multiple user skills, represents the skills
using TF-IDF, calculates Cosine Similarity between the user and
career paths, ranks the results, and returns the Top-3
recommendations.

The project also includes handling for situations where the user's
skills do not match the available recommendation vocabulary.

---

## Author

**Mohammad Youniss Sarwari**

AI Internship

````



