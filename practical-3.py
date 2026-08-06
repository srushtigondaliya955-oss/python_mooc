students = []

# Subject names
subjects = ["Python", "DBMS", "OS", "Network", "Web"]

# Accept 10 students data
for i in range(2):

    print("\nEnter details of Student", i + 1)

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []

    for sub in subjects:
        m = int(input("Enter " + sub + " Marks: "))

        while m < 0 or m > 100:
            print("Marks should be between 0 and 100")
            m = int(input("Enter " + sub + " Marks again: "))

        marks.append(m)

    student = {
        "roll": roll,
        "name": name,
        "marks": tuple(marks)
    }

    students.append(student)


# Calculate total, percentage and grade

for s in students:

    total = sum(s["marks"])
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"

    elif percentage >= 75:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 40:
        grade = "D"

    else:
        grade = "F"


    s["total"] = total
    s["percentage"] = percentage
    s["grade"] = grade



# Display Student Details

print("\n------ Student Details ------")

for s in students:

    print("\nRoll:", s["roll"])
    print("Name:", s["name"])
    print("Marks:", s["marks"])
    print("Total:", s["total"])
    print("Percentage:", s["percentage"])
    print("Grade:", s["grade"])



# Class Average Percentage

total_percentage = 0

for s in students:
    total_percentage += s["percentage"]

average = total_percentage / len(students)

print("\nClass Average Percentage:", average)



# Highest and Lowest Scorer

highest = students[0]["total"]
lowest = students[0]["total"]


for s in students:

    if s["total"] > highest:
        highest = s["total"]

    if s["total"] < lowest:
        lowest = s["total"]



print("\nHighest Scorer:")

for s in students:
    if s["total"] == highest:
        print(s["name"])



print("\nLowest Scorer:")

for s in students:
    if s["total"] == lowest:
        print(s["name"])



# Students above class average

print("\nStudents Above Average:")

for s in students:

    if s["percentage"] > average:
        print(s["name"])



# Failed Students

print("\nFailed Students:")

for s in students:

    for m in s["marks"]:

        if m < 40:
            print(s["name"])
            break



# Grade Wise Dictionary

grade_dict = {}


for s in students:

    grade = s["grade"]

    if grade not in grade_dict:
        grade_dict[grade] = []

    grade_dict[grade].append(s["name"])



print("\nGrade Wise Students:")

print(grade_dict)



# Alphabetical order names

names = []

for s in students:
    names.append(s["name"])


names.sort()


print("\nAlphabetical Order Names:")

for n in names:
    print(n)



# Second Highest Scorer

highest = 0
second = 0


for s in students:

    if s["total"] > highest:

        second = highest
        highest = s["total"]

    elif s["total"] > second and s["total"] != highest:

        second = s["total"]



print("\nSecond Highest Scorer:")

for s in students:

    if s["total"] == second:
        print(s["name"])



# Subject Highest Average

subject_total = [0,0,0,0,0]


for s in students:

    for i in range(5):

        subject_total[i] += s["marks"][i]



subject_average = []


for x in subject_total:

    subject_average.append(x / 10)



max_index = subject_average.index(max(subject_average))


print("\nSubject with Highest Average Marks:")

print(subjects[max_index])



# Duplicate Names

duplicate = []


for i in range(len(names)):

    for j in range(i+1, len(names)):

        if names[i] == names[j]:

            duplicate.append(names[i])



print("\nDuplicate Names:")

if len(duplicate) == 0:

    print("No Duplicate Names")

else:

    print(duplicate)