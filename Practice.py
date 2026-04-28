import pandas as pd
import numpy as np

#Load the a CSV file and view first row
df=pd.read_csv("JPM.csv")
print(df.head())

#checking the datatype
print(df.dtypes)

#covert date column to datetime and set as index
df['Date']=pd.to_datetime(df['Date'])
df.set_index('Date',inplace=True)

#checking missing values
print(df.isnull().sum())

#creating the daily routine column
df['Daily Return']=(df['Close']-df['Open'])/df['Open']

#finding the highest and lowest value
print(df['Close'].max())
print(df['Close'].min())

#filtering the rows where close>200
filterd=df[df['Close']>200]

#finding the top 5 highest volume days
top5=df.sort_values(by='Volume',ascending=False).head(5)
print(top5)

#calculate 7-day moving average
df['MA_7']=df['Close'].rolling(7).mean()

#monthly average closing price
monthly_avg=df['Close'].resample('M').mean()
print(monthly_avg)

#standard deviation of return
returns=df["Daily Return"].dropna().values
print(np.std(returns))

#create price range column
df['Price Range']=df['High']-df['Low']

#finding the with highest voluatility
print(df[df['Price Range']==df['Price Range'].max()])

#saving new csv file
df.to_csv("jpm_cleaned.csv",index=False)
