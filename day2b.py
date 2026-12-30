class New:
    x=10 # data member inside of class
    def display(self):  #data member function of class
        print('hello python')
obj = New()
obj.display()
print(obj.x)

#constructor
class NewClass:
    def __init__(self):  #constructer declation(called)
        print("constructor always execute first")
    def show(self):    #member function inside of class
        print('welcome to class level programming')

obj = NewClass()  #crating a object
#print(obj)
obj.show()
obj1 = NewClass()

#parametarize constructor
class Hod:
    def __init__(self,name,mobile_no,email_id):
        self.name = name
        self.email = email_id
        self.mobileno = mobile_no
    def show(self):
        print('name = ',self.name)
        print('age = ',self.email)
        print('rollno = ',self.mobileno)
obj = Hod('Arjun',3034562767,"vaishnavi@gmail.com")
obj.show()

#instance variable
class New:
    def __init__(self):
        self.a = 10
obj1 = New()
obj2 = New()
obj3 = New()
obj1.a = 20
obj2.a = 40
print(obj1.a)
print(obj2.a)
print(obj3.a)

#static variable
class New:
    a = 10
    def __init__(self):
        self.name="vaishnavi"
obj1 = New()
obj2 = New()
obj3 = New()
New.a = 50
print(obj3.a)

class College:
    collegename = "Modern college"  #static variable (1 memory)
    def __init__(self):
        self.studentname = "vaishnavi" #instance variable(3 seprate memory)
principle = College() #object creation
teacher = College()
accountant = College()
print("principle=",principle.collegename,".....",principle.studentname)
print("teacher=",teacher.collegename,"....",teacher.studentname)
print("accountant=",accountant.collegename,"....",accountant.studentname)
College.collegename="Sipna" # second way to add static variable
principle.studentname="Ashish"
print("principle=",principle.collegename,"....",principle.studentname)
print("teacher=",teacher.collegename,"....",teacher.studentname)
print("accountant=",accountant.collegename,"....",accountant.studentname)

#static method
class Student:
    #by using class name we can access static method
    @staticmethod #decorater
    def get_personal_detail(firstname,lastname):
        print("your personal details=",firstname,lastname)
    @staticmethod
    def contact_detail(mobil_no, rollno):
        print("your contact detail=",mobil_no,rollno)
Student.get_personal_detail("Vaishnavi","Bhende")
Student.contact_detail(3425637893, 1011)

#declaring instance variable outside a class by using object
class Student:
    def __init__(self): #constructor
        self.s_name = "vaishnavi"
        self.s_rollno = 101  #declaring a instance var inside a class

    def getdata(self):
        self.s_mb = 5345275646 #declaring the instance var inside a class
obj = Student()
obj.getdata()
del obj.s_mb
obj.s_branch = "cs" #adding instance variable by using object
print(obj.__dict__)

#WAP to return multiple value at a time
def arithmatic(val_1, val_2): # called function
    add = val_1 + val_2
    sub = val_1 - val_2
    mul = val_1 * val_2
    div = val_1 / val_2

    return add,sub,mul,div

val_1 = int(input("Enter Value 1:"))
val_2 = int(input("Enter Value 2:")) 
# print(arithmatic(val_1, val_2)) #calling function
result = arithmatic(val_1, val_2)
print("Arithmatic result =",result)

#How many types of arguments we pass in function
#1. positional argument

def information(firstname, lastname):
    print(firstname)
    print(lastname)

information('Vaishnavi', 'Bhende')

#2. Keyword argument

def information(firstName, lastName):
    print(firstName)
    print(lastName)
firstName = 'Vaishnavi'
lastName = 'Bhende'
information(firstName, lastName)

#3.Default argument

def cityName(city='Nashik'): #pass value for default argument
    print(city)

cityName('Mumbai')
cityName('Amravati')
cityName()

#4. variable length arg/ variable number of argument

def cityNames(*name): # * means ready to access all argument
    print(name)
    pass

cityNames('Amravati','Karanja','Pune','Nagpur') # number of argument or lenght of argument

#WAP to enter day name and check it is weekend or working day:
day= input("Enter a day name")
if day == "Saturday" or day=="SUNDAY" or day == "SATURDAY" or day == "sunday":
    print("weekend")
else:
    print("working day")

#WAP for change calculation with respect to total amount
Amount = int(input("Please Enter Amount for Withdraw"))
print("100 notes=",Amount//100)
print("50 notes=",(Amount % 100) // 50)
print("20 notes=",((Amount % 100)%50)//20)
print("10 notes=",(((Amount % 100) % 50)% 20)//10)
print("5 notes=",((((Amount % 100)%50)%20)%10)//5)
print("2 notes=",(((((Amount%100)%50)%20)%10)%5)//2)
print("1 notes=",((((((Amount % 100)%50)%20)%10)%5)%2)//1)
