# student =[10, 30, 50,76]
# student.append(50)
# student.insert(1,1)
# print("Information :",student)
# # Creating a tuple
# coordinates = (10, 20, 30)

# # Trying to change a tuple like: coordinates[0] = 15 will cause an ERROR!
# print("Tuple:", coordinates)


#dictonary key-value pair(1 jon er info)
# studentInfo = {"name": "Alice", "age": 20, "grade": "A"}
# print(studentInfo["name"])
# print(studentInfo["age"])
# print(studentInfo["grade"])
# print(studentInfo.keys())
# print(studentInfo.values())
# print(studentInfo.items())

#dictonary using list
# info = {

#     "name" : ["mina","sima","lima"],
#     "age" : [20,30,40],
#     "city" : ["dhaka", "pabna", "stlhet"],
#     "grade" :["A","B","C"]
#  }
# print(info["name"])
# print(info["age"])
# print(info)
numbers ={x:x**3 for x in range (10)}#cube
print(numbers)
for key in numbers :
    print(key, ":", numbers[key])


num = {x:x**2 for x in range (5)}
print(num)
for key in num :
 print(key, ":", num[key])