import  pandas as pd

#
# #load data
# titanic =pd.read_csv('titanic.csv')
#
# print(titanic.info())
# ages=titanic['Age']
# print(ages.head())
#
# age_sex=titanic[['Age', "Sex",'Pclass' ]]
# print(age_sex.head())
#
# above_50=titanic[titanic['Age'] >50]
# print(above_50)
#
# #isin()
# class_23=titanic[titanic['Pclass'].isin([2, 3])]
# print(class_23)
#
# # notna()
# age_no_na=titanic[titanic['Age'].notna()]
# print(age_no_na)
#
# print(890-714)
#
# #loc & iloc

#create data
# data={
#     'name':['Omar', "alim",'salim'],
#     'age':[27,39,20],
#     'city':['Urumqi','Hoten', 'Aksu']
# }
#
# df=pd.DataFrame(data)
# print(df)
# df.index=['a','b','c']
# print(df)
# #loc
# print(df.loc['a'])
# print('---------------------------')
#
# print(df.loc[['a','b']])
# print('---------------------------')
# print(df.loc['a':'c'])
#
# #iloc
# print('------------- iloc----------------')
# print(df.iloc[0])
# print(df.iloc[0,2])
# print(df.iloc[[0,2]])
# print(df.iloc[0:3])

