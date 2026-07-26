#python dictionary
#key-value pair
#immutable objects 
'''student ={
    "ID" : [20,21,22,23],
    "Name" : ["Nisi", "Nisha", "Nidhi", "Nikita"],
    "CGPA" : [2.0, 3.0, 4.0 ,5.0],
    "Major" :["Computer Science", "Mathematics", "Physics", "Chemistry"]

}

print(student ["ID"][2])
print(student ["Name"][2])
print(student ["CGPA"][2])
print(student ["Major"][2])'''


'''capital = {
    "Bangaldesh" : "Dhaka",
    "India" : "New delhi",
    "Pakistan" : "Islamabad"
}

print(capital .keys())
print(capital. values())
print(capital.items())
print(capital)'''

numbers ={x:x**3 for x in range (10)}#cube
print(numbers)
for key in numbers :
    print(key, ":", numbers[key])