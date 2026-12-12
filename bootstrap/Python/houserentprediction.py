import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
output_folder = "output"
if not os.pathexists(output_folder):
    os.makedirs(output_folder)
filename = input("Enter CSV filename (e.g. Housing.csv):")
try:
    HouseDF = pd.read_csv(filename)
    print("\nDataset loaded successfully!")
except FileNotFoundError:
    print("Error: CSV file not found!")
    exit()
print("\nFIRST FIVE ROWS")
print(HouseDF.head())
print("\nLAST FIVE ROWS")
print(HouseDF.tail())
print("\nRANDOM FIVE ROWS")
print(HouseDF.sample(mins(5, len(HouseDF))))
print("\nDATASET SHAPE")
print("Rows:", HouseDF.shape[0])
print("Columns:", HouseDF.shape[1])
print("\nCOLUMN NAMES")
print(HouseDF.columns.tolist())
print("DATASET INFORMATION")
HouseDF.info()
print("\nSTATISTICAL SUMMARY")
print(HouseDF.describe())
print("\nDATA TYPES")
print(HouseDF.dtypes)
print("\nMISSING VALUE")
print(HouseDF.isnull().sum().sum())
print("\nTOTAL MISSING VALUES")
print(HouseDF.isnull().sum())
print("\nDUPLICATE ROWS")
print(HouseDF.duplicated().sum())
HouseDF = HouseDF.drop_duplicates()
print("\nShape after removing duplicates:")
print(HouseDF.shape)
numeric_df = HouseDF.select_dtypes(include=np.number)
print("\nNUMERICAL COLUMNS")
print(numeric_df.colums.tolist())
categorical_df = HouseDF.select_dtypes(
    include=["object", "category"]
)
print("\nCATEGORICAL COLUMNS")
print(categorical_df.columns.tolist())
print("\nUNIQUE VALUES IN EACH COLUMN")
for column in HouseDF.columns:
    print(column, ":", HouseDF[columns].nunique())
plt.figure(figsize=(10, 5))
sns.heatmap(
    HouseDF.isnull(),
    cbar=False,
    cmap="viridis"
)
plt.title("Missing Values Heatmap")
plt.tight_layout()

plt.savefig(output_folder + "/missing_values.png")

plt.show()

numeric_df.hist(

figsize=(14, 10),

bins=20,

edgecolor="black"

)

plt.suptitle("Distribution of Numerical Features")

plt.tight_layout()

plt.savefig(output_folder + "/histograms.png")

plt.show()

if numeric_df.shape[1] >= 2:

pair_plot = sns.pairplot(numeric_df)

pair_plot.savefig(output_folder + "/pairplot.png")

plt.show()

correlation_matrix = numeric_df.corr()

print("\nCORRELATION MATRIX")

print(correlation_matrix)

plt.figure(figsize=(12, 8))

sns.heatmap(

correlation_matrix,

annot=True,

cmap="coolwarm",

linewidths=0.5,

fmt=".2f"

)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig(output_folder + "/correlation.png")

plt.show()

for column in numeric_df.columns:

plt.figure(figsize=(8, 4))

sns.boxplot(x=HouseDF[column])

plt.title("Boxplot of " + column)

plt.tight_layout()

plt.savefig(

output_folder + "/boxplot_" + column + ".png"

)

plt.show()

print("\nOUTLIER ANALYSIS")

for column in numeric_df.columns:

Q1 = HouseDF[column].quantile(0.25)

Q3 = HouseDF[column].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR

upper_limit = Q3 + 1.5 * IQR

outliers = HouseDF[

(HouseDF[column] < lower_limit) |

(HouseDF[column] > upper_limit)

]

print(column, "Outliers:", len(outliers))

for column in categorical_df.columns:

print("\nValue counts for:", column)

print(HouseDF[column].value_counts().head(10))

for column in categorical_df.columns:

plt.figure(figsize=(10, 5))

HouseDF[column].value_counts().head(10).plot(

kind="bar",

edgecolor="black"

)

plt.title("Category Distribution: " + column)

plt.xlabel(column)

plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(

output_folder + "/category_" + column + ".png"

)

plt.show()

HouseDF.to_csv(

output_folder + "/cleaned_housing.csv",

index=False

)

print("\nCleaned dataset saved successfully!")

print("\n===================================")

print(" EDA ANALYSIS COMPLETED")

print("===================================")

print("Total Rows:", HouseDF.shape[0])

print("Total Columns:", HouseDF.shape[1])

print("Numerical Features:", numeric_df.shape[1])

print("Categorical Features:", categorical_df.shape[1])

print("\nAll graphs are saved in the output folder.")

print("Thank you for using House Price EDA!")