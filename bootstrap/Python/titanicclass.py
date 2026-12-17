import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Titanic Dataset.csv')
print(data.head(5))
print(data.isnull().sum())
plt.boxplot(data['Age'].dropna())
plt.title("Age Distribution")
plt.ylabel("Age")
plt.show()
plt.boxplot(data['Pclass'].dropna())
plt.title("Passenger Class Distribution")
plt.ylabel("Passenger Class")
plt.show()