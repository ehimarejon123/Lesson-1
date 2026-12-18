import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('Titanic Dataset.csv')
print(data.head(5))
print(data.dtypes)
nominal_cat = ['Name', 'Ticket', 'Cabin']
ordinal_cat = ['Embarked', 'Gender']
print(data['Gender'].value_counts())

gender_categories = ['Female', 'Male']

data['Gender'] = pd.Categorical(data['Gender'], categories=gender_categories, ordered=True)

median_index = np.median(data['Gender'].cat.codes)
median_gender = gender_categories[int(median_index)]

print(median_gender)

print(data['Emmbarked'].value_counts())

embarked_categories = ['S', 'C', 'Q']

data['Embarked'] = pd.Categorical(data['Embarked'], categories=embarked_categories, ordered=True)

median_index = np.median(data['Embarked'].cat.codes)
median_embarked = embarked_categories_categories[int(median_index)]

print(median_embarked)