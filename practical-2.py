# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 16:30:55 2026

@author: Srushti Gondaliya
Enrollment No:-250160450341
week1-practical2
Student Marks Analysis

Create a Python program to:
Store marks of 10 students in a list.
Convert the list into tuples.
Store student names and marks in a dictionary.
Find:
Highest marks,Lowest marks,Average marks
Display students scoring above average.
Remove duplicate marks using sets.
"""

# List
marks = [80, 70, 90, 60, 85, 70, 95, 60, 75, 90]
#print("Marks List:", marks)

# Tuple
marks_tuple = tuple(marks)
#print("Tuple:", marks_tuple)

# Dictionary
students = {
    "Priya": 80,
    "Riya": 70,
    "Diya": 90,
    "Ditina": 60,
    "Manu": 85,
    "Ravina": 70,
    "Prahi": 95,
    "Pihu": 60,
    "Mahira": 75,
    "Sayana": 90
}
print("Dictionary:", students)

# Highest Marks
print("Highest Marks:", max(marks))

# Lowest Marks
print("Lowest Marks:", min(marks))

# Average Marks
average = sum(marks) / len(marks)
print("Average Marks:", average)

# Students Above Average
print("\nStudents Above Average:")
for name in students:
    if students[name] > average:
        print(name, ":", students[name])

# Remove Duplicate Marks
unique_marks = set(marks)
print("\nUnique Marks:", unique_marks)
