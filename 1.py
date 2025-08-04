import pandas as pd
 
data = {
 'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
 'Age': [24, 27, 22, 23, 26],
 'Score': [85, 91, 78, 88, 90],
 'City': ['Delhi', 'Mumbai', 'Chennai', 'Hyderabad', 'Kolkata']
}
df = pd.DataFrame(data)
print(df['Name'])

print(df[['Name', 'Score']])
"""
df.to_csv('friends.csv',index=False)
df.head(2) #shows top 2
df.tail(2) #shows bottom 2
pd.read_csv('kannah.csv')
kannah['speed'][0]
kannah['speed][0]=50 # it changes speed but gives warning to not change 
#row ko acces karne ko index hot hai
#col ko access karne ko coloumn nam hota haii
"""
 
print(df.loc[2])


print(df.iloc[1])

print(df.loc[2, 'City'])
 
print(df.iloc[2, 3])

print(df.loc[1:3])

print(df.iloc[1:4])