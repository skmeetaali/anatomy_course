"""
#np
#array
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(type(arr), " ", arr)

# slicing 
# start included , end is not included
print(arr[2:4])

# start = 0
print(arr[:4])

# step
print(arr[::2])

#filtering
print(arr[arr > 3])

#sum
print(np.sum(arr))

#mean
print(np.mean(arr))

#median
print(np.median(arr))

#argmax
print(np.argmax(arr))

#std
print(np.std(arr))

#argmin
print(np.argmin(arr))

#2d array 
twoD = np.array([
    [1,2,3,4,5],
    [6,7,8,9,10]]
)
print(twoD)

#column access
print(twoD[:, 2])
"""
#assignment
import numpy as np
marks = np.array([45, 67, 82, 39, 91, 74, 56, 88, 63, 95])
print(len(marks))

"""
First element
Last element
Fourth element
First five elements
Every second element
Array in reverse order
"""
print(marks[0])
print(marks[-1])
print(marks[:5])
print(marks[::2])
print(marks[::-1])

"""
Add 5 to every student's marks.
Subtract 3 from every value.
Multiply every value by 2.
Find the square of every value.
"""
add = marks+5
print(add)
square = marks**2
print(square, "square")


"""
Total marks using sum()
Average marks using mean()
Highest marks
Lowest marks, Median marks
Standard deviation
Display all marks greater than or equal to 60.
Display all marks greater than 80.
"""

sum = np.sum(marks)
print("sum", sum)

mean = np.mean(marks)
print("mean", mean)

print("max min median std ", np.argmax(marks), " ", np.argmin(marks), " ", np.median(marks), " ", np.std(marks))
print("marks > 60 ", marks[marks >= 60])
print("marks > 80 ", marks[marks>80])


scores = np.array([
    [78, 85, 91],
    [65, 72, 68],
    [90, 88, 94],
    [55, 69, 73]
])
"""

Write code to:
Display the second student's marks.
Display the marks of all students in the second subject.
Calculate the average marks of each student.
Calculate the average marks of each subject.
Find the highest score in the complete array.
"""

print("second student marks ", scores[1])
print("scores of all in 2nd subject ",scores[:,1])
print("avg for all", np.mean(scores, axis=1))
print("highest score", np.argmax(scores))
