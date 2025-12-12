#function with in a function: Nested
#def outer ():
#    print("outer")
#    def inner():
#        print("inner")
#    inner()
#outer()


#def func():
#    print("This is function")
#func()

#def func(a,b,c):
#    print("This is function with arguments:",a,b,c)
#func(10,20,30)

#def func(*a): #variable length arguments
#    print("This is function with single argument:",a) 
#func(10, 20, 30) 


#def func(**a):
#    print("This is function with single argument:",a)
#func(a = 10, b = 20)  #TypeError: func() got an unexpected keyword argument 'b'

def outer():
    print("outer function")
    def inner():
        print("inner function")
    inner()
outer()

def add(x, y):
    print(x+y)
def sub(x, y):
    print(x-y)