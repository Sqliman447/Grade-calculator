matric_number = input("Enter matric num: ")
student_name = input("Enter student name: ")

def get_grade(total_score):
    if total_score >= 70:
        return "A" , 5
    elif total_score >= 60:
        return "B" , 4
    elif total_score >= 50:
        return "C" , 3
    elif total_score >= 45:
        return "D" , 2
    elif total_score >= 40:
        return "E" , 1
    else :
        return "F" , 0

def get_number(message, low, high):
    while True:
        try:
            value = float(input(message))
            if low <= value <= high:
                return value
            print("Enter a number between", low, "and", high)
        except ValueError:
            print("Invalid input. Enter a number.") 
               
num_courses = int(input("How many courses? "))
courses = []
total_points = 0
total_credits = 0
for i in range(num_courses):
    print("Course", i + 1)
    course_name = input("Enter course name:")
    credit_units = int(input("Enter credit units: "))
    ca_score = float(input("Enter CA score: "))
    exam_score = float(input("Enter exam score: "))
    total_score = ca_score + exam_score
    grade, point = get_grade(total_score)
    course_points = point * credit_units
    courses.append([course_name, credit_units, total_score, grade, course_points])
    total_points = total_points + course_points
    total_credits = total_credits + credit_units

cgpa = total_points / total_credits

print()
print("STUDENT RESULT REPORT")
print("Matric number:", matric_number)
print("Name:", student_name)
print()
print(f"{'Course':<15}{'Units':<8}{'Score':<8}{'Grade':<8}{'Points':<8}")

for c in courses:
    print(f"{c[0]:<15}{c[1]:<8}{c[2]:<8}{c[3]:<8}{c[4]}")

print()
print("Total credits:", total_credits)
print("Total points", total_points)
print(f"CGPA: {cgpa: .2f}")
