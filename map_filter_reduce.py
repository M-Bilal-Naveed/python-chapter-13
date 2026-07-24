from functools import reduce

#map
l =[1,2,3,4,5,6,7,8]

square = lambda x : x*x

sqList = map(square, l)

print(list(sqList))

#filter
def even(n):
    if (n%2 == 0):
        return True
    return False

onlyEven = filter(even, l)
print(list(onlyEven))

#reduce

sum = lambda a,b : a+b

print(reduce(sum,l))