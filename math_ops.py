list=list(map(int,input().split()))
def mean(list):
    return sum(list)/len(list)
def median(list):
    list=list.sort()
    n=len(list)
    mid=n//2
    if n%2==0:
        return (list[mid-1]+list[mid])/2
    else:
        return list[mid]
