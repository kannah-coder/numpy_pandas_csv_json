import csv
with open("cust.csv","r") as f:
    r=csv.reader(f,delimiter=";")
   
    for row in r:
        print(row[0],row[1])
        print(row)
    