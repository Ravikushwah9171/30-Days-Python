# with open("demo.txt","w") as f:
#     f.write("Welcome to python\n")

with open("notes.txt","r") as f:
    for line_no , line in enumerate(f, start = 1):
        print(line_no,line.strip())