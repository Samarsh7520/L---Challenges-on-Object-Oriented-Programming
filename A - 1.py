class overload:
    def __init__(self,var):
        self.var = var 
    def __lt__(self, other):
        if self.var<other.var:
            return "Ob1 is less than ob2"
        else:
            return "Ob2 is less than ob1"
        
ob1 = overload(45)
ob2 = overload(34)
print("Passed Value ",ob1.var, "and", ob2.var)
print(ob1<ob2)
ob3 = overload(45)
ob4 = overload(45)
print("Passed Value ",ob3.var, "and" ,ob4.var)
print(ob3==ob4)