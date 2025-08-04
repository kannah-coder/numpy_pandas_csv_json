import csv
with open("cust.csv","r") as f:
    r=csv.reader(f,delimiter=";")
    next(r)
    for row in r:
        if len(row)>=3:
            if int(row[1].strip())>15:
                print(row[0],row[2])
        else:
            print("incomplete row",r)
            
        
    f.close()