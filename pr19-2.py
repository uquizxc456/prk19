import pandas as pd
fl1="D:\pr19\massive.txt"
df=pd.read_csv(fl1,sep=" ", header=None)
s1=pd.Series(df[0])
s2=pd.Series(df[1])
s3=pd.Series(df[2])
m=set(s1)&set(s2)&set(s3)
fl2="D:\pr19\one.txt"
with open(fl2,"w") as f:
    for n in m:
        f.write(str(n)+"\n")
print("записано")