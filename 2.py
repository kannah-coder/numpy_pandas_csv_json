import pandas as pd
import numpy as np
data = {
 'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
 'Attendance (%)': [95, np.nan, 88, None, 76, 85],
 'Test Score': [80, 90, None, 70, None, 88],
 'City': ['Delhi', None, 'Chennai', 'Hyderabad', 'Mumbai', None]
}
df = pd.DataFrame(data)
# Detect missing values
df.isnull()
# Count missing values
df.isnull().sum()
# Drop rows with any missing values
df.dropna()
# Drop columns with any missing values
df.dropna(axis=1)
# Drop rows with all missing values
df.dropna(how='all')
# Drop rows with fewer than 2 non-null values
df.dropna(thresh=2)
# Fill missing values with constant
df.fillna('Not Available')
# Fill numeric values with column mean
df['Attendance (%)'] = df['Attendance (%)'].fillna(df['Attendance (%)'].mean())
df['Test Score'] = df['Test Score'].fillna(df['Test Score'].mean())
# Forward fill
df.fillna(method='ffill')
# Backward fill
df.fillna(method='bfill')
# Interpolation
df.interpolate()

df.isnull().any()

df['City'] = df['City'].fillna('Unknown')