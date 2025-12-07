import pandas as pd
from pandas import DataFrame

print("Pandas Succesful !")

# DataFrame, Series

# create DataFram
data={
    'name':['amat','samat','alim'],
    'age':[27,29,39],
    'city':['Urumqi','Hoten','Kashgar'],
    "job":['web developer','Data Engineer','ML Engineer']
}
print(data)

print("###############################")
df=DataFrame(data)
print(df)

new_name =df["name", "age", "salary"]

phone_num=df["phone-number"]

print(new_name)

print(df['name'])
print()

# Create Series
ages =pd.Series([25,40,70,60], name ="age")
print(ages)



