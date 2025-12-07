import  pandas as pd

data ={
    "name":['Ali','Sara','Sali','Hasan','Ali',None ],
    'Age':[23, '18', 21,25,23,40],
    'city':['Aksu','Hoten','aksu','Urumqi','Aksu','gulja']
}

df=pd.DataFrame(data)
print(df)

#check missing value   None, NaN
# print(df.isnull().sum())
# print(df['Age'])
#
# df['Age'] =df['Age'].fillna(df['Age'].mean())
# print(df['Age'])
#
# print(df['name'])
#
#
# print('--------------fixed----------------')
# df['name']=df['name'].fillna('Gulmire')
# print(df['name'])

# df=df.dropna()
# print(df)

df=df.drop_duplicates()
print(df)


df['Age']=df['Age'].astype(int)
print(df['Age'])

print(df['city'])

df['city']=df['city'].str.strip().str.upper()
print(df['city'])

df2 =df.rename(columns={'name':'Student_name', 'Age':'Student_age', 'city':'City_name'})
print(df2)

# threshold =len(df)*0.05
