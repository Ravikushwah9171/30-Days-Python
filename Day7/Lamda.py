nums = [1,2,3,4,5,6,7,8]
square_of_even = [n*n for n in nums if n%2==0]
print(square_of_even)


prices = {"pen":10, "bag":559,"book":120}
costly = {item:p for item , p in prices.items() if p>100}
print(costly)

students = [("Asha",82),("ravi",91),("pankaj",76)]
students.sort(key = lambda s: s[1],reverse = True)
print(students)

# students.sort()  sort the original list
# key = define which value to sort by
# lambda s   takes one student marks
#s[1]  return student marks 
#reverse=True  assending order

