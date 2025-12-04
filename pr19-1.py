import pandas as pd
df=pd.read_csv("D:\pr19\masiv.csv",sep=",",encoding="cp1251",header=None)
df.columns=["name","phone","city"]
name=input("введіть ім'я: ")
res=df[df["name"]==name]
if res.empty:
    print("нема такого")
else:
    print(res)