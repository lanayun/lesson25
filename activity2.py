d1 = {1,2,3,4,5}
d2 = {"a","b","c","d","e"}
new = zip(d1,d2)
print(list(new))
l1 = [1,2,3,4,5]
l2 = [6,7,8,9,0]
for i,g in zip(l1,l2[::-1]):
    print(i,g)

d2 = ["a","b","c","d","e"]
new = {d2:l1 for d2,l1 in zip(d2,l1)}
print(new)