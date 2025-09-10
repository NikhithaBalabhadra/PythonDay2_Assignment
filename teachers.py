teachers=[]
def subjects(coursecode,course):
    global teachers
    teachers.append(coursecode,course)
    return teachers
def viewTeachers():
    global teachers
    return teachers