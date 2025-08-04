 # 3. Electricity Consumption Analysis
"""
import numpy as np

units = np.random.randint(100, 500, 10)
squared_load = np.square(units)
log_growth = np.log(units)
ceil_units = np.ceil(units)

print("Original units:", units)
print("Squared load:", squared_load)
print("Log growth:", log_growth)
print("Ceil units:", ceil_units)
"""
"""
# 4. Investment Growth Projection
investment = np.linspace(10000, 50000, 5)
exp_growth = np.exp(investment / 1e5)
volatility = np.sqrt(investment)
rounded = np.round(exp_growth, 2)

print("Original investment:", investment)
print("Exponential growth:", rounded)
print("Volatility (sqrt):", volatility)
"""
"""
# 5. Student Performance Tracker
marks = np.random.randint(30, 100, 60).reshape(15, 4)
failed_marks = marks[marks < 50]
passed_all = np.sum(np.all(marks >= 50, axis=1))

print("Marks matrix:\n", marks)
print("Failed marks:", failed_marks)
print("Students passed all subjects:", passed_all)
"""
#Invest code
"""
import numpy as np

stock = np.random.randint(100, 501, (5, 4))
print("Original Stock:\n", stock)

selected = stock[[0, 2, 4]].copy()
stock[[0, 2, 4]] += 50

print("\nSelected Products Before Restock:\n", selected)
print("\nUpdated Stock:\n", stock)
"""

#student csv file
"""
import csv

students = []
num_students = 2  # Example: 2 students
num_subjects = 3  # Example: 3 subjects
subjects = ["Math", "Science", "English"]

# Sample data (no user input for easy execution)
students.append(["Alice", 85, 90, 78])
students.append(["Bob", 70, 88, 92])

with open("scorecard.csv", "w", newline="") as file:
    writer = csv.writer(file,delimiter=",")
    writer.writerow(["Name"] + subjects)
    writer.writerows(students)

with open("scorecard.csv", "r") as file:
    reader = csv.reader(file,delimiter=",")
    next(reader)
    for row in reader:
        scores = list(map(int, row[1:]))
        avg = sum(scores) / len(scores)
        print(f"{row[0]} average: {avg:.2f}")

"""
"""
import json

books = [
    {"title": "Book A", "author": "Author 1", "price": 450, "genre": "Fiction"},
    {"title": "Book B", "author": "Author 2", "price": 650, "genre": "Sci-Fi"},
    {"title": "Book C", "author": "Author 3", "price": 800, "genre": "Non-Fiction"},
]

with open("books.json", "w") as file:
    json.dump(books, file)

with open("books.json", "r") as file:
    loaded_books = json.load(file)
    for book in loaded_books:
        if book["price"] > 500:
            print(book)

"""