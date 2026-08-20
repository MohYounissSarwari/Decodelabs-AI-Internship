"""
AI Internship - Project 3
AI Tech Stack Recommender

Author: Mohammad Youniss Sarwari

Description:
This project implements a content-based recommendation system
that recommends career paths based on the user's skills and
interests.

The system uses:
- TF-IDF for text feature representation
- Cosine Similarity for comparing user preferences with job roles
- Sorting to rank recommendations
- Top-3 filtering to provide the best career recommendations

The system also handles a cold-start/no-match situation when
none of the user's entered skills are available in the dataset.
"""


import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# AI INTERNSHIP - PROJECT 3
# AI TECH STACK RECOMMENDER
# ============================================================


# ============================================================
# 1. LOAD DATASET
# ============================================================

df = pd.read_csv("recommendation_items.csv")


print("=" * 60)
print("             AI TECH STACK RECOMMENDER")
print("=" * 60)

print("\nDataset loaded successfully!")
print("Number of job roles:", len(df))


# ============================================================
# 2. USER INPUT
# ============================================================

print("\n" + "=" * 60)
print("USER SKILLS / INTERESTS")
print("=" * 60)

print("\nEnter at least 3 skills or interests.")
print("Example: Python, Machine Learning, Statistics")

user_input = input(
    "\nEnter your skills/interests separated by commas: "
)


user_preferences = [
    item.strip()
    for item in user_input.split(",")
    if item.strip()
]


# Check minimum number of inputs
if len(user_preferences) < 3:

    print("\nError: Please enter at least 3 skills or interests.")

    exit()


print("\nYour Skills / Interests:")

for number, preference in enumerate(
    user_preferences,
    start=1
):
    print(f"{number}. {preference}")


# ============================================================
# 3. TF-IDF VECTORIZATION
# ============================================================

vectorizer = TfidfVectorizer(
    lowercase=True
)


# Fit TF-IDF ONLY on the job-role skills.
# This creates the common vocabulary.
role_vectors = vectorizer.fit_transform(
    df["Skills"]
)


# Transform user input using the same vocabulary.
user_text = " ".join(user_preferences)

user_vector = vectorizer.transform(
    [user_text]
)


# ============================================================
# 4. COLD-START CHECK
# ============================================================

vocabulary = set(
    vectorizer.get_feature_names_out()
)


user_terms = [
    preference.lower()
    for preference in user_preferences
]


matched_terms = [
    term
    for term in user_terms
    if term in vocabulary
]


if not matched_terms:

    print("\n" + "=" * 60)
    print("NO MATCH FOUND")
    print("=" * 60)

    print(
        "\nNone of your entered skills/interests "
        "were found in the recommendation dataset."
    )

    print(
        "\nPlease try skills related to:"
    )

    print(
        "technology, programming, data, cloud, "
        "design, testing, or cybersecurity."
    )

    exit()


# ============================================================
# 5. COSINE SIMILARITY
# ============================================================

similarity_scores = cosine_similarity(
    user_vector,
    role_vectors
)[0]


# ============================================================
# 6. CREATE AND SORT RESULTS
# ============================================================

results = pd.DataFrame({

    "Role": df["Role"],

    "Similarity": similarity_scores

})


# Highest similarity first
results = results.sort_values(
    by="Similarity",
    ascending=False
)


# ============================================================
# 7. TOP 3 RECOMMENDATIONS
# ============================================================

top_3 = results.head(3)


print("\n" + "=" * 60)
print("             RECOMMENDED CAREER PATHS")
print("=" * 60)


for rank, (_, row) in enumerate(
    top_3.iterrows(),
    start=1
):

    role = row["Role"]

    score = row["Similarity"] * 100

    print(f"\n{rank}. {role}")

    print(
        f"   Match Score: {score:.2f}%"
    )


# ============================================================
# 8. COMPLETION
# ============================================================

print("\n" + "=" * 60)
print("Recommendation completed successfully!")
print("=" * 60)