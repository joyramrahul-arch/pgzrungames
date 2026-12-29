# we can only convert a list into set.
num_list= [1,1,2,2,3,3,4,4,5,6,6,7]
num_set= set(num_list)

# printing the set
print(num_set)

# checking if index number works in sets
# print(num_set[2])
# index numbers don't work with sets

# check if element exists in the set
if 8 in num_set:
    print('Yes it is in there')
else:
    print('No not there')

# Adding elements to the set
num_set.add(8)
print(num_set)

# removing elements to the set
num_set.remove(4)
print(num_set)


num_set.discard(9)
print(num_set)
# discard does not give an error when element not present but remove does give an error

new_set= set([])
# how to make an empty set to use later

# set operation - Union, Intersection, Difference, Symmetric Difference
a= {1,2,3,4,5}
b= {2,4,7,8,9}

# Union means addition/combination of both sets
union_set= a.union(b)
print(f'Union: {union_set}')
print(a|b)

# Intersection finds the common elements between both the sets
interset= a.intersection(b)
print(f'Intersection: {interset}')
print(a&b)

# Difference finds elements in a but not in b
ab = a.difference(b)
ba= b.difference(a)
print(f'A-B: {ab}')
print(f'B-A: {ba}')
print(a-b)
print(b-a)

# symmetric difference (Union-Intersection)
symdiff= a.symmetric_difference(b)
print(f'Symmetric Difference: {symdiff}')
print(a^b)