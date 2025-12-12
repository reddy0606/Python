#single inheritance
#class parent():
#    def output(self):
#       print("I'm the parent class")
#class child(parent):
#   def outputc(self):
#        print("I'm the child class")
#c= child()
#c.output() #output of parent class
#c.outputc() #output of child class


#multilevel inheritance
#class grandfather():
#    def outputgf(self):
#        print("I'm the grandfather class")
#class father(grandfather):
#    def output(self):
#        print("I'm the father class")
#class child(father):
#    def outputc(self):
#        print("I'm the child class")
#c=child() 
#c.outputc() #output of child class
#c.output() #output of father class
#c.outputgf() #output of grandfather class


#multiple inheritance
#class father():
#    def outputgf(self):
#        print("I'm the father class")
#class mother():
#   def output(self):
#        print("I'm the mother class")
#class child(father,mother):
#    def outputc(self):
#        print("I'm the child class")
#c=child()
#c.outputc() #output of father class
#c.output() #output of child class
#c.outputgf() #output of grandfather class


#hierarchical inheritance
class father():
    def outputgf(self):
        print("I'm the father class")
class child1(father):
    def output(self):
        print("I'm the child1 class")
class child2(father):
    def outoutc(self):
        print("I'm the child2 class")
c=child1()
c2=child2()
c.output() #output of child1 class
c.outputgf() #output of father class
#c2.outputc() #output of child2 class
c2.outputgf() #output of father class