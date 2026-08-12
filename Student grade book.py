student = "Steve,Bob,Gary,Geroge,John".split(",")
grade   = "A,B,C,D,F".split(",")
def get_average(students, grades):
    # map letter grades to grade points
    grade_points = {"A":4.0, "B":3.0, "C":2.0, "D":1.0, "F":0.0}
    points = []
    for g in grades:
        g = g.strip().upper()
        if g in grade_points:
            points.append(grade_points[g])
    if not points:
        return 0.0
    return sum(points)/len(points)

class_average = get_average(student, grade)
print(f"Class average: {class_average}")
print("Student Grades:")
for i in range(min(len(student), len(grade))):
    print(f"{student[i].strip()}: {grade[i].strip()}")