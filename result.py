name = input("Enter student name: ")

m1 = int(input("Enter marks of MATHS: "))
m2 = int(input("Enter marks of ENGLISH: "))
m3 = int(input("Enter marks of SCIENCE: "))
m4 = int(input("Enter marks of SOCIAL SCIENCE: "))
m5 = int(input("Enter marks of COMPUTER: "))


total = m1 + m2 + m3 + m4 + m5

percentage = total / 5

print("\n STUDENT RESULT ")
print("Student Name:", name)
print("MATHS:", m1)
print("ENGLISH:", m2)
print("SCIENCE:", m3)
print("SOCIAL SCIENCE:", m4)
print("COMPUTER:", m5)

print("Total Marks:", total)
print("Percentage:", percentage, "%")

if m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")