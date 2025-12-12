#c = ()
#print(type(c))


#c = (1, 2, 3, 4, 11,1111,123,1234, "Sai")
#print(c[-1])
#print(c[0:4:2]) #Slicing in tuple
#print(max(c))


#t1 = (1, 2, 3)
#t2 = (4, 5, 6)
#print(t1 + t2)  # Concatenation of tuples

#c = (1, 2, 3, 4, 5, 444, 5555, 6666, 7777)
#print(c * 2)  # Repetition of tuple

#for i in (1, 2, 3, 4, 5, 444, 5555, 6666, 7777):
#    print(i) # Iteration over tuple


#c = (1, 2, 3, 4, 5, 444, 5555, 6666, 7777)
#print(11 in c)  # Membership testing in tuple showinf as False
#print(4 in c)   # Membership testing in tuple showing as True


#t1 = (1, 2, 3, 4, 5)
#t2 = (4, 5, 6, 7, 8)
#t3 = t1 + t2
#print(t3.count(4))  # Count occurrences of 4 in the concatenated tuple


t1 = (1, 2, 3, 4)
t2 = (5, 6, 7, 8)
print(t1 is t2)