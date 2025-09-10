import students,teachers,results
from students import regno
from teachers import coursecode,course
id=int(input("reg no of student"))
name=input("student name")
print(students.addStud(regno,name))
print(students.viewStudents())
id=int(input("course code"))
name=input("course name")
print(teachers.subjects(coursecode,course))
print(students.viewTeachers())