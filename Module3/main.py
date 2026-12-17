"""
cash = 2
age = 19
nationality = "kosovar"

if cash >= 5:
    print("ju keni vo")
else:
    print("ju nuk keni vo")

if age>= 18:
    if nationality == "kosovar":
        print("ki te drejt vote")
    else:
        print("nuk ki te drejt vote per shkak te nacionalitetit")
else:
    print("nuk ki te drejt vote per shkak te moshes")
"""
student_gpa = 3.2
student_score = 50


if student_gpa >= 3.5:
    if student_score >=75:
        print("100% burse")
    elif student_score >=50:
        print("50% burse")
else:
    print("skape sen")


qualifyGPA = 3.5

if student_gpa >= qualifyGPA and student_score >=75:
    print("100 got it")
elif student_gpa >= qualifyGPA and student_score >=50:
    print("u got 50")
else:
    print("sen")