# -*- coding: utf-8 -*-
"""
Spyder Editor

@author: Srushti Gondaliya
Enrollment No:-250160450341
week1-practical  Student Information System
create a variables to store student information(Rollno,Name,Age,Marks)
perform arithmetic operations to calculate total and percentage
use logical Operatorsto determine whether the student has passed (minimum 40 marks in each subject)
Display the result using formatted output.
Comment diffrent secti"ons of the program appropariately
"""""
# Student Information System

n = int(input("Enter Number of Students: "))

subjects = ["Maths", "Science", "English"]

for i in range(n):
    print("\n========== Enter Details of Student", i + 1, "==========")

    roll_no = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))

    marks = []

    # Input marks only
    for j in range(3):
        while True:
            mark = int(input(f"Enter {subjects[j]} Marks (0-100): "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Invalid Marks! Enter marks between 0 and 100.")

    # Calculate total and percentage
    total = sum(marks)
    percentage = (total / 300) * 100

    # Pass/Fail
    if marks[0] >= 40 and marks[1] >= 40 and marks[2] >= 40:
        result = "PASS"
    else:
        result = "FAIL"

    # Display Result
    print("\n========== Student Result ==========")
    print("Roll No    :", roll_no)
    print("Name       :", name)
    print("Age        :", age)

    print("\nSubject-wise Marks")
    for j in range(3):
        print(subjects[j], ":", marks[j])

    print("\nTotal Marks :", total, "/300")
    print("Percentage  : {:.2f}%".format(percentage))
    print("Result      :", result)
