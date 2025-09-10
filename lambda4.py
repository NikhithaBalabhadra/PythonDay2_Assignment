from functools import reduce
dimensions=[2,3,5]
list=reduce(lambda x,y:x*y,dimensions)
print(list)