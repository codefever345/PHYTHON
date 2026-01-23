marks = {
    "Student 1": {"Subject 1": 78, "Subject 2": 82, "Subject 3": 91, "Subject 4": 66},
    "Student 2": {"Subject 1": 88, "Subject 2": 93, "Subject 3": 72, "Subject 4": 81},
    "Student 3": {"Subject 1": 64, "Subject 2": 73, "Subject 3": 86, "Subject 4": 90}
}

def avg_each_student(a):
    for student, subjects in a.items():
        tot = 0
        c = 0
        for mark in subjects.values():
            tot += mark    # manually add
            c =len(marks['Student 1'])       # manually count
        avg = tot / c
        print(student, "Average:", avg)

avg_each_student(marks)
