#from ast import pattern 
'''Regular Expressions (regex) are patterns used to match, search, and manipulate strings. 
In Python, they’re handled by the built-in re module.'''

#import re 
#pattern = 'apple' 
#test = "I've an apple and orange" 

#res = re.search(pattern, test)
#print(res)

#Method-2
#import re

#pattern = r'\d+' 
'''\d → In regex, this matches any digit (0–9). 
(+ → Means one or more occurrences of the preceding element.)'''

#test = "There is a 12 apple and 30 orange"
#res = re.findall(pattern, test)
#print(res)


#Model-3
import re
pattern = 'apple'
replacement = 'Banana'
test = 'I have an apple and apple pice.'
print(test)
res = re.sub(pattern, replacement, test)
print(res)