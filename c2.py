import csv

while True:
    cont=input("if you want to add data of student press yes or no:")
    if cont.lower()=="yes":
        s=input("enter studentname: ")
        r=input("enter rollno: ")
        c=input("enter code: ")
        with open("cust.csv","a",newline='') as f:
            w=csv.writer(f,delimiter=";")
            w.writerow([s,r,c])
            f.close()
    else:
        print("successfully existed ")
        break        
            
