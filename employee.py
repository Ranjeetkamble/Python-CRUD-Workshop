class Employee:
    def __init__(self, id, name, sal, dept):
        self.id = id
        self.name = name
        self.sal = sal
        self.dept = dept
    
    def toTuple(self):
        return (self.id, self.name, self.sal, self.dept)

if(__name__ == '__main__'):
    e1 = Employee(101, 'Rajesh', 50000, 'Software developer')
    print(e1.toTuple())