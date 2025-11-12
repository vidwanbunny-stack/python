# a={20,30,40,40,50}
# #we can add only single number
# a.add(34)
# print(a)

# a={0,40,50,60,60}
# #we can update multiple numbers
# a.update({20,10})
# print(a)

# a={20,30,40}
# a.remove(20)
# print(a)
# a.pop()
# print(a)

# set operations
# a={12,40,50,30,59,30,60,"vidwan"}
# b={12,40,50,30,59,30}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
# print(a.symmetric_difference(b))
# print(a.issuperset(b))

# frozenset
a={20,30,50,60,0,90}
b=frozenset(a)
print(b)
c=list(b)
c.append("redddy are royals")
print(c)



