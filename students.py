students=[]
def addStud(regno,name):
    global students
    students.append(regno,name)
    return students
def viewStudents():
    global students
    return students