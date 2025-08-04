import csv 
with open("cust.csv","w",newline="") as f:
    w1=csv.writer(f,delimiter=";")
    w1.writerows([["custcode" ,"custname","amount"],
                 ['001','nihir','8000']])
    f.close()