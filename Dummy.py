class father():
    def fun1(self):
        print("This is Father")
class child(father):
    def child1(self):
        print("This is chaild1")
class child(father):
    def child2(self):
        print("This is chaild2")   
father = fun1()
child.child2()
child.child1()