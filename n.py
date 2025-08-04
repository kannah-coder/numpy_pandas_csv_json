import pandas as pd
import numpy as np

dict1={
    "name":["kanah","vaibhav","ashwin","pragnith"],
    "marks":[90,80,70,89],
    "city":["golconda","adilabad","karimnagar","manchiral"]
}
df=pd.DataFrame(dict1,index=[1,2,3,4])
print(df) 

#df.to_csv('friend.csv')
# if we write df.to_csv('friend.csv,index=False) there would be no index 
print(df.head(2)) #first 2 dataframe
print(df.tail(1)) # last 1 dataframe
print(df.describe()) # it is statitical analysis
ser=pd.Series(np.random.rand(5))
print("seires : ",ser)
print(type(ser))
new=pd.DataFrame(np.random.rand(5,2),index=np.arange(5))
print(new )
print(type(new))
new[0][0]=0.3 
#dtype will change into object
print(new.dtypes)
print(new) 
print("indexes is :",new.index)
print("to numpy converting: ",new.to_numpy)
# now you can apply the numpy operations as it is converted to numpy like sorting,transpore
print(new.T)
print("reverse sorting: ",new.sort_index(axis=1,ascending=False))
print(type(new[0])) # it returns series
# if u use new2=new.copy() then new2[0][0]=143 does not change becauz it copy of it nah 
new2=new # it is the view of new to new2 by changing new2 ,new also changes 
new[0][0]=143
print(new) 

new.columns=list("AB")
print("after renaming:",new)
a=new.loc[0,0]=264

print("we use generally this method neither copy nor pointing : ",a)
new.drop("B",axis=1) # axis =1 coloumns drop default em petakapothe pedthe row drop 
print("after dropping:",new.drop("B",axis=1)) 
r=new.loc[[1,2],['A','B']]
"""
r=new.loc[:,['A',0]] # to print all rows
r=new.loc[[1,2],:] # to pritn all cols
"""
print("particular printing: ",r)
print("removing condition ",new.loc[(new['A']<1)]) # ahh row ne lepesthadi 
 # it can be selected by index kan nam or column ka nam

"""
kannah=pd.read_csv('kannah.csv')
kannah['speed'][0]=50 # it gives you warning later we will know about it
"""
"""
pandas is open soure data analysis library written in python
it leverages to power and spped of numpy to make data analysis and preprocessing easy for data scientists
it provides rich and higly robust data operations 
series is 1d array with indexes in dataframe
dataframe is a tabular spreadsheet like structure representing rows each of which contains one or multiple columns
"""

#iloc
# it is used for like performing operations only by using index values but in loc nam use karte to nam rakte hai 
"""
new.drop([1,2],axis=0,inplace=True) # this is used to change drop data permanently it is like new=new.drop([1,2],axis=0) 
"""
print("using iloc: ",new.iloc[[1,2],[0,1]])

#duplicate values
#new.loc[:,['B']]=None # it makes all valus of b none
print(new.loc[:,["B"]].isnull()) # it returns True when there is  0 

# if we write new.dropna() it removes NaN and NaT duplicates values you know that row default
# if new.dropna(how='all',axis=1) It drops rows (or columns) **only if ** all values in that row/column are NaN (i.e., None, np.nan)
#new.drop_duplicates(subset=[],keep=use here "first","last",False,True,etc..like that )
 # few operation
 #new.shape
 #new.info()
 #new.describe()
 #new.max()
 #new.min()
 #new.count()
 #new.corr()
 #new.mean()
 #new.median()
 #new.std()
 
