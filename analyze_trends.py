import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load merged data
df = pd.read_csv("all_courses.csv")

print("✅ Data loaded for analysis!")
print(df.head())

# Basic info
print("\n📈 Total courses:", len(df))
print("📚 Platforms:", df["platform"].unique())

# --- 1️⃣ Number of Courses by Platform ---
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="platform", palette="Set2")
plt.title("Number of Courses by Platform")
plt.xlabel("Platform")
plt.ylabel("Count of Courses")
plt.tight_layout()
plt.show()

# --- 2️⃣ Most Common Subjects ---
plt.figure(figsize=(10,6))
df["subject"].value_counts().head(10).plot(kind="bar", color="skyblue")
plt.title("Top 10 Subjects Offered Across Platforms")
plt.xlabel("Subject")
plt.ylabel("Number of Courses")
plt.tight_layout()
plt.show()

# --- 3️⃣ Average Rating by Platform ---
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="platform", y="rating", palette="coolwarm", errorbar=None)
plt.title("Average Rating by Platform")
plt.xlabel("Platform")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.show()

# --- 4️⃣ Distribution of Ratings ---
plt.figure(figsize=(8,5))
sns.histplot(df["rating"].dropna(), bins=20, kde=True, color="purple")
plt.title("Distribution of Course Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.tight_layout()
plt.show()