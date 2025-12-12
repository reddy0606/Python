class demo():
    def __init__ (self, a,b):
        self.__a=a #public member
        self._b=b #protected member
class demo2(demo):
    def output(self):
        print((self._b)) #accessing protected member of parent class
d=demo2(10,30)
d.output()
