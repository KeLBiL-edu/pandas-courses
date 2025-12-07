import pandas as pd

data ={
    'name':['Ali','Aygul', 'Hakan'],
    'math':[80,90,70],
    'uyghur':[75,85,60],
    'science':[90,100,65]
}

df=pd.DataFrame(data)
print(df)

df["average"]=df[['math','uyghur','science']].mean(axis=1)

def get_grade(avg):
    if avg >=90:
        return 'A'
    elif avg >=80:
        return 'B'
    elif avg >=70:
        return 'C'
    else:
        return 'D'

df['grade']=df['average'].apply(get_grade)
print(df)