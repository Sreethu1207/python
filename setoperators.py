# union  return all elements in the two sets
set1={"apple","banana","cherry"}
set2={"apple","google","microsoft","banana"}
set3={1,3,5,7,"apple"}
set4=set1.union(set2,set3)
print(set4)
set4=set1|set2|set3
print(set4)

# intersection  return common elements in two sets
set4=set1.intersection(set2)
print(set4)
set4=set1&set2&set3
print(set4)

# difference returns the difference of two sets gets first elements only in the first set not in second
set4=set1.difference(set2)
print(set4)
set4=set1-set2
print(set4)

# symmetric_difference  returns elements that are not common in both sets
set4=set1.symmetric_difference(set2)
print(set4)
set4=set1^set2
print(set4)


# intersection update: update the original set not assigned or stored into another set
set1.intersection_update(set2)
print(set1)

# symmetric_difference_update:update the original set not assigned or stored into another set
set1.symmetric_difference_update(set2)
print(set1)

# copy
x={1,2,3,4}
y={2,3}
z=x.copy()
print(z)

print(y.issubset(x))
print(sum(x))
print(min(x))
print(max(x))


# frozenset created like set but after creating cannot change
fs=frozenset((1,3,5,7))
print(fs)




