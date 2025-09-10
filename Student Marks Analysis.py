students={
    "Asha":78,
    "Nikki":98,
    "Akshi":87,
    "Visali":76
}
avg_marks=sum(students.values())/len(students)
topper=max(students,key=students.get)
sorted_students=dict(sorted(students.items(),key=lambda x:x[1],reverse=True))
print("Average Marks",avg_marks)
print("Topper:",topper)
print("Sorted students:",sorted_students)
print("Topper:",topper,"with marks",students[topper])
