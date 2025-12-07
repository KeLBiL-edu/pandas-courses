
import pandas as pd


#
# s=pd.Series([10,20,30], name="numbers")
# print(s)
#
# data ={
#     "name":['alim','Gumire','sabit'],
#     'Age':[25,30,35]
# }
# dataf=pd.DataFrame(data)
# print(dataf)


df=pd.read_csv('titanic.csv')

print(df.head())
print(df.info())
print(df.describe())

name =df['Name']
print(name)
filter_age=df[df['Age'] > 30]
print("---------age bigger then 30---------")
print(filter_age)

name.to_csv('name.csv', index=False)


filter_age.to_excel("filte_age.xlsx", sheet_name="agebigger30", index=False)



filter_age_child=df[df['Age'] < 3]
print(filter_age_child)

dfs=pd.read_sql()


print("--------------xlse file ------------")
dfx=pd.read_excel('filte_age.xlsx')
print(dfx)


print("--------------json file ------------")


filter_age_child.to_json('file.json', orient='records', lines=True)
dfj=pd.read_json("file.json", lines=True)
print(dfj)




