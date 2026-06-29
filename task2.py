import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("train.csv")

print(df.head())

print(df.info())

print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df.drop("Cabin", axis=1, inplace=True)

print(df.isnull().sum())

plt.figure(figsize=(6,4))

sns.countplot(data=df, x="Survived")

plt.title("Survival Distribution")
plt.xlabel("Survived")
plt.ylabel("Number of Passengers")

plt.savefig("survival_distribution.png")
plt.show()

plt.figure(figsize=(6,4))

sns.countplot(data=df, x="Sex", hue="Survived")

plt.title("Survival by Gender")

plt.savefig("survival_by_gender.png")
plt.show()

plt.figure(figsize=(6,4))

sns.countplot(data=df, x="Pclass", hue="Survived")

plt.title("Survival by Passenger Class")

plt.savefig("survival_by_class.png")
plt.show()

plt.figure(figsize=(8,5))

sns.histplot(df["Age"], bins=30, kde=True)

plt.title("Age Distribution")

plt.savefig("age_distribution.png")
plt.show()

numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8,6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig("correlation_heatmap.png")
plt.show()

print("\nKey Insights:")
print("- Female passengers had a higher survival rate than males.")
print("- First-class passengers survived more often than third-class passengers.")
print("- Most passengers were between 20 and 40 years old.")
print("- Passenger fare has a positive relationship with survival.")

