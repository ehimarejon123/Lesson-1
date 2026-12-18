import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Titanic Dataset.csv')
print(data.head(5))
minimum_age = data['Age'].min()
print('Minimum Age :', minimum_age)
maximum_age = data['Age'].max()
print('Maximum Age :', maximum_age)
bins = [0, 15, 30, 45, 60, 75]
data['binned_age'] = pd.cut(data['Age'], bins)
print(data[['binned_age', 'Age']].head())
age_labels = ['Young', 'Young Adult', 'Middle Aged', 'Middle-older Age', 'Senior']
data['binned_age'] = pd.cut(data['Age'], bins, labels=age_labels)
print(data['binned_age'].value_counts())
data['binned_age'].value_counts().plot(kind='bar')
plt.title('Dance Class Age Distribution')
plt.xlabel('Ages')
plt.ylabel('Count')
plt.xticks(rotation=30)
plt.show()
labels = ['PassengerId', 'Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
for label in labels:
    print('Distribution of', label)
    sns.histplot(data[label].dropna(), kde=True)
    plt.title('Distribution of' + label)
    plt.xlabel(label)
    plt.ylabel(frequency)
    plt.show()
    print('Skewness -', data[label].skew())
    print('---------------------------- ')
print('Applying Log Transformation')
data['Log_SibSp'] = np.log1p(data['SibSp'])
data['Log_Parch'] = np.log1p(data['Parch'])
data['Log_Fare'] = np.log1p(data['Fare'])
print(data[['SibSp', 'log_SibSp']].head())
print(data[['Parch', 'log_Parch']].head())
print(data[['Fare', 'log_Fare']].head())
sns.histplot(data['SibSp'], kde=True)
plt.title('Original SibSp Distribution')
plt.show()
sns.histplot(data['log_SibSp'], kde=True)
plt.title('Log Transformed SibSp Distribution')
plt.show()
sns.histplot(data['Parch'], kde=True)
plt.title('Original Parch Distribution')
plt.show()
sns.histplot(data['log_Parch'], kde=True)
plt.title('Log Transformed Parch Distribution')
plt.show()
sns.histplot(data['Fare'], kde=True)
plt.title('Original Fare Distribution')
plt.show()
sns.histplot(data['log_Fare'], kde=True)
plt.title('Log Transformed Fare Distribution')
plt.show()
print('Skewness Before Transformation')
print('SibSp :', data['SibSp'].skew())
print('Parch :', data['Parch'].skew())
print('Fare :', data['Fare'].skew())
print('Skewness After Transformation')
print('Log SibSp :', data['log_SibSp'].skew())
print('Log Parch :', data['log_Parch'].skew())
print('Log Fare :', data['log_Fare'].skew())
print('Dataset Shape :', data.shape)
print('Dataset columns :', data.columns)
print('Missing Values :')
print(data.isnull().sum())
print('Data Types :')
print(data.dtypes)
print('Statistical Summary :')
print(data.describe())
print('Age Group Distribution :')
print(data['binned_age'].value_counts())
print('Survival Distribution :')

print(data['Survived'].value_counts())

sns.countplot(x='Survived', data=data)

plt.title('Survival Count')

plt.show()

sns.countplot(x='Pclass', data=data)

plt.title('Passenger Class Count')

plt.show()

sns.countplot(x='Gender', data=data)

plt.title('Gender Distribution')

plt.show()

sns.boxplot(x='Survived', y='Age', data=data)

plt.title('Age vs Survival')

plt.show()

sns.boxplot(x='Pclass', y='Fare', data=data)

plt.title('Fare by Passenger Class')

plt.show()

print('Final Dataset Preview')

print(data.head(10))