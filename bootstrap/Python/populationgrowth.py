import pandas as pd
import matplotlib.pyplot as plt
filename = "country.csv"
countries_df = pd.read_csv(filename)
countries = countries_df
print("Original Dataset:")
print(countries.head(3))
c_52 = countries.loc[countries['year'] == 1952]
print("\nData for 1952:")
print(c_52.head())
c_07 = countries.loc[countries['year'] == 2007]
print("\nData for 2007:")
print(c_07.head())
print("\nType of c_52:", type(c_52))
c_merge = c_52.merge(
    c_07,
    left_on='country',
    right_on='country'
)
print("\nMerged Dataset:")
print(c_merge.head())
c_merge = c_merge.drop(
    ['year_x', 'year_y'],
    axis=1
)
print("\nAfter dropping year columns:")
print(c_merge.head())
c_merge['population_growth'] = (
    c_merge['population_y'] - c_merge['population_x']
)
print('\nPopulation Growth:')
print(c_merge.head())
print('\nTesting the calculaton:')
print(31889923 - 8425333)
print('\nShape and Type:')
print(c_merge.shape)
print(type(c_merge))
c_merge = c_merge.sort_values(
    'population growth',
    ascending=False
).head(10)
print("\nTop 10 Countries:")
print(c_merge)
c_merge = c_merge.reset_index()
print("\nAfter resetting index:")
print(c_merge.head(10))
print("\nShape:", c_merge.shape)
c_merge = c_merge.drop(
    ['year_x', 'year_y'],
    axis=1
)
print('\nFinal Dataset Shape:')
print(c_merge.shape)
print("\nTop 10 Countries with The Highest Population Growth:")
print(c_merge)
names = c_merge['country']
pop_grow = c_merge['population_growth'] / 10**6
plt.figure(figsize(15, 9))
plt.bar(names, pop_grow, width=0.6)
plt.xlabel('Country')
plt.ylabel('Population Growth (Millions)')
plt.title(
    'Top 10 Counntries with the Biggest Population Growth from 1952 to 2007'
)
plt.xticks(rotation=45)
for x, y in zip(name, pop_grow):
    label = "{:.2f}".format(y)
    plt.annotate(
        label,
        (x, y),
        textcoords="offset points",
        xytext=(0, 10),
        ha='center'
    )
plt.tight_layout()
plt.show()