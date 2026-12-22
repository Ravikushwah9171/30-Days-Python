city = ["Bhopal","Indore","Gwalior"]
code = ["462003","462004","462005"]

input = input("Enter code : ")

for i in range(0,len(code)):
    if code[i]==input:
        print(city[i])
