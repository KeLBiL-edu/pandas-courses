import  pandas as pd

titanic =pd.read_csv("titanic.csv")

# print(titanic[['Age','Fare']].mean())
# print(titanic[['Age','Fare']].median())
# print(titanic[['Age', 'Fare']].mode())

# print(titanic.describe())
# print(titanic[['Age','Fare']].describe())
#
# DataFrame_agg =titanic.agg(
#     {
#         'Age':['min','max','median','skew'],
#         'Fare':['min','max','median','skew']
#     }
# )
# print(DataFrame_agg)
print(titanic.groupby('Sex')['Age'].mean())

print(titanic.groupby(['Sex','Pclass'])['Fare'].mean())

print(titanic['Pclass'].value_counts())









