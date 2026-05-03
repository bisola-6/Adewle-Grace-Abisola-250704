# getting students data
def get_student_data():
    name = input("Enter student name :")
    score = int(input("Enter student score: "))
    return name, score

def calculate_grade(score):
    if score >= 50:
        return "Pass"
    else: 
        return "Fail"
    
def display_result(name, score, grade):
    print(name)
    print(score)
    print(grade)
name, score = get_student_data()
grade = calculate_grade(score)
display_result(name, score, grade)