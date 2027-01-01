# import pandas as pd

# a=[1,2,3,4,5,6]
# s=pd.Series(a)
# print(s)

import pandas as pd

data= { "Name":["Anushka","Sonal","Nmarata","Sakshi","Payal","Teena"],
       "age":["21","22","23","24","25","26"],
       "City":["pune","mumbai","Delhi","solapur","Surat","Kolhapur"],
       "Salary":[10000,20000,30000,40000,50000,60000] }
df=pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.size)

# a=[1,2,3,4,5]
# b=pd.Series(a,index=[11,22,33,44,55])
# print(b)

a=[10,20,30,40,50]
b=pd.Series(a)
# print(b.mean())
# print(b.sum())
# print(b.min())
# print(b.max())


a={"Name":["anushka","komal","Sakshi","raj","maya","teena","rutuja"],
   "Age":[18,23,45,56,78,89,34],
   "City":["Pune","solapur","mumbai","satara","delhi","surat","kolhapur"],
   "Salary":[10000,20000,30000,40000,50000,60000,70000],
   "Department":["IT","Sales","marketing","cs","HR","Accounts","QC"]
    }
b=pd.DataFrame(a,index=[1,2,3,4,5,6,7])
print(b)
# print(b.head(3))
# print(b.tail(2))
# print(b.info())
# print(b.dtypes)
# print(b[["Name","Age"]])
# print(b.columns)
# print(b.shape)
# print(b.size)
# print(b.describe())