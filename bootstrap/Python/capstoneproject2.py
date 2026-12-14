import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os
warnings.filterwarnings('ignore')
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10,6)
os.makesirs("plots", exist_ok=True)
try:
    df = pd.read_csv("heart.csv")
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: heart.csv filenot found.")
    exit()
print("\nFIRST FIVE ROWS")
print(df.head())
print("\nLAST FIVE ROWS")
print(df.tail())
print("\nDATASET SHAPE")
print(df.shape)
print("\nCOLUMN NAMES")
print(df.columns.tolist())
print("\nDATASET SIZE")
print(df.size())
print("\nDATA TYPES")
print(df.dtypes())
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())
print("\nMISSING VALUES")
print(df.isnull().sum())
print("\nTOTAL MISSING VALUES")
print(df.isnull().sum().sum())
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())
print("\nDATASET INFORMATION")
df.info()
print("\nUNIQUE VALUES")
print(df.nunique())
print("\nSEX VALUE COUNTS")
print(df['sex'].value_counts())
print("\nTARGET VALUE COUNTS")
print(df['target'].value_counts())
print("\nTHAL VALUES COUNTS")
print(df['thal'].value_counts())
print("\nTARGET PERCENTAGE")
print(df['target'].value_counts(normalize=True) * 100)
print("\nAVERAGE AGE")
print(df['age'].mean())
print("\nMAXIMUM AGE")
print(df['age'].max())
print("\nMINIMUM AGE")
print(df['age'].min())
print("\nAVERAGE CHOLESTEROL")
print(df['chol'].mean())
print("\nAVERAGE RESTING BLOOD PRESSURE")
print(df['tresbps'].mean())
print("\nHEART DISEASE BY SEX")
print(df.crosstab(df['sex'], df['target']))
print("\nAVERAGE AGE BY TARGET")
print(df.groupby('target'),['age'].mean())
print("\nAVERAGE CHOLESTEROL BY TARGET")
print(df.groupby('target'),['chol'].mean())
print("\nCORRELATION MATRIX")
print(df.corr(numeric_only=True))
df.hist(figsize=(15, 12), layout=(5, 3), bins=15)
plt.suptitle("Distribution of All Features")
plt.tight_layout()
plt.savefig("plots/histograms.png")
plt.show()
df.plot(kind='box', subplots=True, layout=(5, 3),
        figsize=(15, 12), sharex=False)
plt.suptitle("Box and Whisker Plots")
plt.tight_layout()
plt.savefig("plots/boxplots.png")
plt.show()
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='sex', y='chol',
            hue='target', palette='spring')
plt.title("Cholesterol Level by Sex and Target")
plt.savefig("plots/cholesterol_sex.png")
plt.show()
plt.figure(figsize=(12, 8))
sns.heatmap(df.corr(numeric_only=True),

annot=True, cmap='terrain', fmt='.2f')

plt.title("Correlation Heatmap")

plt.savefig("plots/correlation.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='sex', hue='target', palette='husl')

plt.title("Sex vs Heart Disease")

plt.savefig("plots/sex_target.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='target', palette='BuGn')

plt.title("Heart Disease Target Distribution")

plt.savefig("plots/target_count.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='ca', hue='target')

plt.title("Number of Major Vessels vs Target")

plt.savefig("plots/ca_target.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.histplot(data=df, x='age', hue='target',

kde=True, bins=20)

plt.title("Age Distribution by Target")

plt.savefig("plots/age_distribution.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x='target', y='chol', palette='Set2')

plt.title("Cholesterol vs Heart Disease")

plt.savefig("plots/cholesterol_target.png")

plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='age', y='thalach',

hue='target', palette='viridis')

plt.title("Age vs Maximum Heart Rate")

plt.savefig("plots/age_thalach.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.violinplot(data=df, x='target', y='age', palette='Set3')

plt.title("Age Distribution for Each Target")

plt.savefig("plots/age_violin.png")

plt.show()

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='cp', hue='target')

plt.title("Chest Pain Type vs Target")

plt.savefig("plots/chest_pain.png")

plt.show()

plt.figure(figsize=(10, 6))

sns.pairplot(df[['age', 'chol', 'thalach', 'trestbps', 'target']],

hue='target', diag_kind='hist')

plt.savefig("plots/pairplot.png")

plt.show()

print("\nOUTLIER DETECTION")

for column in df.select_dtypes(include=np.number).columns:

Q1 = df[column].quantile(0.25)

Q3 = df[column].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

outliers = df[(df[column] < lower) | (df[column] > upper)]

print(column, ":", len(outliers))

print("\nEDA COMPLETED SUCCESSFULLY!")

print("All plots saved inside the plots folder.")