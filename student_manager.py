students = []

def add_student(name, dob, cutoff, preferences):
    students.append({
        "name": name,
        "dob": dob,
        "cutoff": cutoff,
        "preferences": preferences
    })

def get_students():
    return students
