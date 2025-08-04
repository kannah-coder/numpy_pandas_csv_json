#8 school attendance
"""
import pandas as pd

# Step 1: Create the attendance data
attendance_data = {
    'Mon': ['P', 'A', 'P', 'L', 'P', 'A'],
    'Tue': ['P', 'P', 'A', 'P', 'L', 'P'],
    'Wed': ['A', 'P', 'P', 'A', 'P', 'L'],
    'Thu': ['P', 'L', 'P', 'P', 'P', 'A'],
    'Fri': ['L', 'A', 'P', 'P', 'A', 'P']
}

# Step 2: Create the DataFrame with employee names as index
employees = ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank']
df = pd.DataFrame(attendance_data, index=employees)

print("📋 Full Attendance DataFrame:\n")
print(df)

# Step 3: Display attendance details for a specific employee (e.g., 'Charlie')
print("\n🔍 Attendance for Charlie:\n")
print(df.loc['Charlie'])

# Step 4: Show all employees’ attendance on Wednesday
print("\n📅 Attendance on Wednesday:\n")
print(df['Wed'])

# Step 5: Display the attendance for the first three employees across all days
print("\n👨‍💼 Attendance for first three employees:\n")
print(df.iloc[0:3])
"""

#7 employee attendance
"""

import pandas as pd

# Step 1: Create the attendance data
attendance_data = {
    'Mon': ['P', 'A', 'P', 'L', 'P', 'A'],
    'Tue': ['P', 'P', 'A', 'P', 'L', 'P'],
    'Wed': ['A', 'P', 'P', 'A', 'P', 'L'],
    'Thu': ['P', 'L', 'P', 'P', 'P', 'A'],
    'Fri': ['L', 'A', 'P', 'P', 'A', 'P']
}

# Step 2: Create the DataFrame with employee names as index
employees = ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank']
df = pd.DataFrame(attendance_data, index=employees)

print("📋 Full Attendance DataFrame:\n")
print(df)

# Step 3: Display attendance details for a specific employee (e.g., 'Charlie')
print("\n🔍 Attendance for Charlie:\n")
print(df.loc['Charlie'])

# Step 4: Show all employees’ attendance on Wednesday
print("\n📅 Attendance on Wednesday:\n")
print(df['Wed'])

# Step 5: Display the attendance for the first three employees across all days
print("\n👨‍💼 Attendance for first three employees:\n")
print(df.iloc[0:3])

"""

#9 csv
"""


import pandas as pd

# Step 1: Read CSV file (assuming you already have 'sales_data.csv')
# Sample format:
# EmployeeID,Name,Region,SalesAmount,WeeklyHours
# 101,Alice,North,60000,40
# 102,Bob,South,45000,38
# 103,Charlie,East,70000,30
# ...

df = pd.read_csv('sales_data.csv')  # Ensure this file exists in the same directory

# Step 2: Display the original data
print("📋 Original Sales Employee Data:\n")
print(df)

# Step 3: Flag employees who achieved sales over ₹50,000
df['HighPerformer'] = df['SalesAmount'] > 50000

# Step 4: Extract employees working more than 35 hours per week
working_more_than_35 = df[df['WeeklyHours'] > 35]
print("\n⏱️ Employees Working More Than 35 Hours:\n")
print(working_more_than_35)

# Step 5: Calculate 10% commission using apply() and store in new column
df['Commission'] = df['SalesAmount'].apply(lambda x: x * 0.10)

# Step 6: Calculate total sales across all employees
total_sales = df['SalesAmount'].sum()
print(f"\n💰 Total Sales Across All Employees: ₹{total_sales:,.2f}")

# Step 7: Count employees with commission above ₹6,000
high_commission_count = (df['Commission'] > 6000).sum()
print(f"\n👑 Number of Employees with Commission > ₹6,000: {high_commission_count}")

# Step 8: Display updated DataFrame
print("\n📊 Updated DataFrame with Flags and Commission:\n")
print(df)


"""
#10 department info

"""
import pandas as pd
df1 = pd.DataFrame({
    "Employee_ID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"],
    "Department_ID": [10, 20, 10]
})
df2 = pd.DataFrame({
    "Department_ID": [10, 20],
    "Department_Name": ["HR", "Finance"]
})
merged = pd.merge(df1, df2, on="Department_ID")
print("Merged Data:\n", merged.sort_values("Department_Name"))
"""
