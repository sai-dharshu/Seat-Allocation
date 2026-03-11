def knapsack_allocate(students, departments):
    allotment = {}

    # Sort students by cutoff (merit)
    students.sort(key=lambda x: x["cutoff"], reverse=True)

    for dept in departments:
        seats = dept["capacity"]

        for student in students:
            if seats > 0 and student["name"] not in allotment:
                if dept["name"] in student["preferences"]:
                    allotment[student["name"]] = dept["name"]
                    seats -= 1

    return allotment
