# Save this as seat_allocation_app.py
# Run with: streamlit run seat_allocation_app.py

import streamlit as st

# -----------------------------
# App Title
# -----------------------------
st.title("🎓 College Seat Allocation System")

# -----------------------------
# Available seats in each course
# -----------------------------
seats = {
    "CS": 2,
    "IT": 1,
    "ECE": 1
}

# -----------------------------
# Sidebar: Add students and preferences
# -----------------------------
st.sidebar.header("Add Students")

student_list = []

num_students = st.sidebar.number_input("Number of students to add:", min_value=1, value=1, step=1)

for i in range(num_students):
    st.sidebar.markdown(f"### Student {i+1}")
    name = st.sidebar.text_input(f"Name of student {i+1}", key=f"name{i}")
    pref = st.sidebar.multiselect(
        "Select preferences in order",
        options=list(seats.keys()),
        key=f"pref{i}"
    )
    if st.sidebar.button(f"Add Student {i+1}", key=f"add{i}"):
        if name and pref:
            student_list.append({"name": name, "preferences": pref})
            st.sidebar.success(f"Added {name} with preferences {pref}")
        else:
            st.sidebar.error("Please enter name and preferences")

# -----------------------------
# Seat allocation function
# -----------------------------
def allocate_seats(students, seats_dict):
    seats_copy = seats_dict.copy()  # to not modify original seats
    allocation = {}
    for student in students:
        name = student["name"]
        prefs = student["preferences"]
        allocated = False
        for pref in prefs:
            if pref in seats_copy and seats_copy[pref] > 0:
                allocation[name] = pref
                seats_copy[pref] -= 1
                allocated = True
                break
        if not allocated:
            allocation[name] = "No seat available"
    return allocation

# -----------------------------
# Main app: Allocate seats
# -----------------------------
if student_list:
    st.header("Seat Allocation Results")
    allocation = allocate_seats(student_list, seats)
    for student, course in allocation.items():
        st.write(f"**{student}** => {course}")
