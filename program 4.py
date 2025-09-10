list1=list(map(int,input().split()))
number_count={}
result=[]
for number in list1:
    number_count[list1]=number_count.get(number,0)+1
if(number_count==1):
    result=list.append(number)
print(result)