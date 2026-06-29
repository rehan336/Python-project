'''class Car:
    name='Toyoto'
    color='Red'
obj1=Car()
obj2 =Car()
print(obj1.name)
print(obj2.color)'''
'''class A:
    a=10
    b=20
ob1=A()
ob2=A()
print(ob1.a)
print(ob2.b)'''
'''#MODIFICAITION
class A:
    a=10
    b=20
obj1=A()
obj2=A()
print('Before modification')
print(obj1.a)
print(obj2.b)
print('Accessing using Class name')
print(A.a, A.b)
print()
print('Accessing using Object name')
print(obj1.a, obj2.b)
print(obj2.a, obj2.b)
print()
obj1.a=100
print('After Modification')
print(obj1.a)
print(obj2.a)
print('Modification with class name')
A.b=20
print(A.b)
print(obj1.b)
print(obj2.b)'''
#Real world Example= Bank
'''class Bank:
    bname='SBI'
    block='Hebb'
    IFSC='SBI12'
c1=Bank()
c2=Bank()
c1.name='Rehan'
c1.acno='31334473'
c1.phno='09876543'
c2.name='Bharat'
c2.acno='61334473'
c2.phno='89876543'
print(c1.name,c1.acno,c1.phno)
print(c2.name,c2.acno,c2.phno)'''

#using constructor
'''class School:
    sname='KNSIT'
    loc='Hebbal'
    def __init__(self,name,batch,USN):
           self.name=name
           self.batch=batch
           self.USN=USN
s1=School('Hary','ISE','1KN')
s2=School('Rehan','CS','2KN')
print(s1.name,s1.batch,s1.USN)
print(s2.name,s2.batch,s2.USN)'''

#
class Bank:
    bname='SBI'
    bloc='Hebbal'
    ifsc='SBI1234'
    def __init__(self,name,acno,phno):
          self.name=name
          self.acno=acno
          self.phno=phno
    def display(self):
        print(self.name)
        print(self.acno)
        print(self.phno)
c1=Bank('maaz',789877898778,6546786543)
c2=Bank('rehan',234567890987654,7890789078)
c3=Bank('bharat',87654234556743,657656756)

