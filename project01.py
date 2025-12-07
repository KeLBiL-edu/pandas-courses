import pandas as pd
from  sklearn.linear_model import LinearRegression as Li
import  numpy as np


#create Data
data={
    'month':list(range(1,13)),
    "sales":[1200, 1250, 1280, 1320, 1350, 1400, 1450, 1500, 1520, 1550, 1600, 1650]
}

df=pd.DataFrame(data)

#Machine learning Liner
X=df[['month']]
y=df['sales']
model=Li()
model.fit(X,y)

# predic
test_months =np.array(range(13,19)).reshape(-1,1)
pred_sales =model.predict(test_months)

pred_df=pd.DataFrame({'month':range(13,19), "predicted_sales":pred_sales})
print(pred_df)
