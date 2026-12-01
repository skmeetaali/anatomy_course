"""
tuple = (3,4)
print(tuple.__class__)



#dictionary
student = dict({
    "student_name":input("name"),
    "student_roll_no":int(input("roll")),
    "student_marks":float(input("marks"))
})

print(student)
student={}
student['name']=input('enter name: ')
student['roll_no']=int(input('roll no: '))
student['marks']=float(input('marks: '))
 
print(student)
for i in "Rohan":
    print(i)

#eval
xyz = eval(input("anything  "))
print(type(xyz))
print(xyz)


#spli miltiple input 
a,b,c = [int(i) for i in input("num").split()]
print(a,b,c)
"""

STUDENTS = []  
for i in range(3):
    #name, roll, marks = [x for x in eval(input("data")).split()]
    name = input("name")
    roll = int(input("roll"))
    marks = float(input("marks"))
    STUDENTS.append(
        {
            "name":name, 
            "roll" : roll, 
            "marks": marks
        }
    )
print("Name roll marks")
for std in STUDENTS:
    print(std["name"],std["roll"], std["marks"])