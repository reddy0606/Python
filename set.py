#s = {1, 33, 2, 3, 4, 5}
#print(type(s))
#s.add(6)
#print(s)
#s.update([7, 8, 9])
#print(s)
#s.pop()
#print(s)
#s.remove(4)
#print(s)

#set operations
#set1 = {1, 2, 3} 
#set2 = {4, 5, 6} 
#print(set1.union(set2)) 

#intersection
#set1 = {1, 2, 3, 4}
#set2 = {4, 5, 6} 
#print(set1.intersection(set2)) #{4}

#difference
#set1 = {1, 2, 3, 4}
#set2 = {4, 5, 6}
#print(set1.difference(set2)) #{1, 2, 3}

#issubset
#set1 = {1, 2}
#set2 = {1, 2, 3, 4}
#print(set1.issubset(set2)) #True


#issuperset
#set1 = {1, 2, 3, 4}
#set2 = {1, 2}
#print(set1.issuperset(set2)) #True

#symmetric difference
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(set1.symmetric_difference(set2)) #{1, 2, 5, 6}