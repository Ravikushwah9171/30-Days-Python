import csv,json

# row = [["name","marks"],["Ravi",22],["Pankaj",43]]
# with open("marks.csv","w",newline = "") as f:
#     csv.writer(f).writerow(row)

# with open("marks.csv","r") as f:
#     for row in csv.DictReader(f):
#         # print(row["name"],"->",row["marks"])
#         print(row)



data = {"course":"Python","days":30}

with open("course.json","w") as f:
    json.dump(data,f)

with open("course.json") as f:
    print(json.load(f))