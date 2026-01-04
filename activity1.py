def square(s):
    return s*s
b = [1,2,3,4,5,6,7]
res = map(square,b)
print(list(res))


a = [5,6,7,8]
b = [1,2,3,4]
res = map(lambda x,y:x+y,a,b)
print(list(res))