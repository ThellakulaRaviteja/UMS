# University Management Systemgit based on OOP

import streamlit as st

# Base class : student, teacher
class person:
    def __init__(self, branch: str, name: str) -> None: 
        self.branch = branch
        self.name = name

    # help to display the object in better formatting
    def __str__(self) -> str:
        return f"Name: {self.name} | Branch: {self.branch}"
    
# child1 class: student
class student(person):
    def __init__(self, rollno, name, branch):
        super().__init__(branch, name)
        self.rollno = rollno 

    def __str__(self) -> str:
        return f"{super().__str__()} | Rollno : {self.rollno}"
    

# child2 class: teacher
class teacher(person):
    def __init__(self, subject, name, branch):
        super().__init__(branch, name)
        self.subject = subject

    def __str__(self) -> str:
        return f"{super().__str__()} | subject : {self.subject}"
    

class collage:
    def __init__(self, cname: str):
        self.cname = cname
        self.students = []
        self.teachers = []

    def add_student(self, s: student):
        self.students.append(s)

    def add_teacher(self, t: teacher):
        self.teachers.append(t)

# this function is used to find a collage out of collages.
# if we don't find that particular collage then return none.
def find_collage(cname):
    return next ((c for c in st.session_state.collages if c.cname == cname), None)

# Front end development
st.set_page_config(page_title="University Management System", layout = "wide")

st.title("UNIVERSITY MANAGEMENT")
if "collages" not in st.session_state:
    st.session_state.collages = []

menu_choice = st.sidebar.radio(
    "Select Action",
    (
        "Create New Collage",
        "Add New Student",
        "Add New Teacher",
        "Display students",
        "Display teachers",
        "Display Collages"

    )
)

# Create new collage
if menu_choice == "Create New Collage":
    cname = st.text_input("Enter the New Collage Name")
    if st.button("SUBMIT"):
        if not cname:
            st.error("plese insert some collage name: that is empty")
        elif find_collage(cname):
            st.warning("collage name already exist")
        else:
            st.session_state.collages.append(collage(cname))
            st.success("Successfully Create the collage")

elif menu_choice == "Add New Student":
    if not st.session_state.collages:
        st.info("Please first creat a collage")
    else:
        clgname = st.selectbox("Choose collage", [c.cname for c in st.session_state.collages])

        roll = st.text_input("Roll Number")
        sname = st.text_input("Student Name")
        branch = st.text_input("Branch")

        if st.button("SUBMIT STUDENT RECORD"):
            if not (roll and sname and branch):
                st.error("All information is mandatory: don't leave empty cell")
            else:
                clg = find_collage(clgname)
                obj = student(roll,sname,branch)
                clg.add_student(obj)
                st.success("Student added Successfully")

elif menu_choice == "Add New Teacher":
    if not st.session_state.collages:
        st.info("Please first creat a collage")
    else:
        clgname = st.selectbox("Choose collage", [c.cname for c in st.session_state.collages])

        subject = st.text_input("Enter Subject")
        tname = st.text_input("teacher Name")
        branch = st.text_input("Branch")

        if st.button("SUBMIT TEACHER RECORD"):
            if not (subject and tname and branch):
                st.error("All information is mandatory: don't leave empty cell")
            else:
                clg = find_collage(clgname)
                obj = student(subject,tname,branch)
                clg.add_teacher(obj)
                st.success("Teacher added Successfully")

elif menu_choice == "Display students":
    if not st.session_state.collages:
        st.info("Please first creat a collage")
    else:
        clgname = st.selectbox("Choose collage", [c.cname for c in st.session_state.collages])

        st.subheader(f"STUDENTS IN {clgname}")
        if st.button("DISPLAY"):
            clg = find_collage(clgname)
            for i, s in enumerate(clg.students, 1):
                st.write(f"{i} : {s}")
        else:
            st.warning("NO student found")


elif menu_choice == "Display teachers":
    if not st.session_state.collages:
        st.info("Please first creat a collage")
    else:
        clgname = st.selectbox("Choose collage", [c.cname for c in st.session_state.collages])

        st.subheader(f"TEACHERS IN {clgname}")
        if st.button("DISPLAY"):
            clg = find_collage(clgname)
            for i, s in enumerate(clg.teachers, 1):
                st.write(f"{i} : {s}")
        else:
            st.warning("NO teacher found")

elif menu_choice == "Display Collages":
    st.subheader("All colleges List")
    if not st.session_state.collages:
        st.warning("No collages added yet")
    else:
        for i, c in enumerate(st.session_state.collages, 1):
            st.write(f"{i} : {c.cname}")  



