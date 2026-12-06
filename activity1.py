import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('gapminder(2007).csv')
data.head()
data.info()
print(data.info())
print(data.head())
print(data.isnull().any())
sns.scatterplot(x='gdp_cap', y='life_exp', data=data)
plt.show()
sns.scatterplot(x='gdp_cap', y='life_exp', data=data, hue='continent')

plt.show()
fig, ax = plt.subplots(figsize=(10, 6))
sns.scatterplot(data=data, x='gdp_cap',
                 y='life_exp', size="population",alpha=0.7,hue='continent', sizes=(20, 1000),palette="bright")
plt.show() 
sns.heatmap(data.select_dtypes(include='number').corr(),annot=True)
plt.show()
sns.relplot(data=data,y='life_exp',x='gdp_cap',col='continent',col_wrap=3,height=3)
plt.show()
sns.pairplot(data,hue='continent')
plt.show()