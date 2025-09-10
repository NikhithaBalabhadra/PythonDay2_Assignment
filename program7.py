list1=list(map(int,input().split()))
list2=list(map(int,input().split()))
list3=[]
if x in list1 and x in list2:
    list3.append(x)
print(list3)

inter=list(set(list1)&set(list2))
print(inter)