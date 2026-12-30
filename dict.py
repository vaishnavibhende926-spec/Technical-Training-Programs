fruit = {}
def addone(index):
    if index in fruit:
        fruit[index] +=1
    else:
        fruit[index]=1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))

arr = {} #{1:2,'1':2} by default key value is print
arr[1] = 1
arr['1'] = 2
arr[1] += 1
print(arr)
sum = 0
for k in arr:
    sum += arr[k]
print(sum)

my_dict = {}
my_dict[1] = 1
my_dict['1'] = 2
my_dict[1.0] = 4
print(my_dict)
sum = 0
for k in my_dict:
    sum+=my_dict[k]
print(sum)

my_dict = {}
my_dict[1] = 1
my_dict['1'] = 2
my_dict[1.1] = 4
print(my_dict)
sum = 0
for k in my_dict:
    sum+=my_dict[k]
print(sum)

my_dict = {}
my_dict[(1,2,4)] = 8
my_dict[(4,2,1)] = 10
my_dict[(1,2)] = 12
sum = 0
for k in my_dict:
    sum+= my_dict[k]
print(sum)
print(my_dict)

dict = {'c':97, 'a':96, 'b':98} # key wise sorted
for _ in sorted(dict):
    print(dict[_])

# id function is used to return the address
var = 23
pi = 3.14
name ='vaishnavi bhende'
status = True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))

#why all fundamental datatypes are immutable
#why python is dynamicaly typed language ans: because in run time it decide which datatype is used based on the value it will take a decision 
#python is used both compiler and interpreter compiler convert the source code into the byte code and interpreter run according to machine level language

math = 50
chem = 50
phy = 50
english = 60
print(id(math))
print(id(chem))
print(id(phy))
print(id(english))#when the value is same then it assign the same address

#type casting
print(int(3.14))
#print(int(10+5j))
print(int(True))#1
print(int(False))#0
#print(int("4.22"))
print(int("4"))
#print(int("vaishnavi"))

#float() used to convert
print(float(3))#3.0
#print(float(50+2j))
print(float(True))#1.0
print(float(False))#0.0
print(float(4.22))
print(float("4"))
#print(float("name"))

#complex() used to convert
print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.5"))
#print(complex("name"))
print(complex(5,-3))
print(complex(True,False))

#bool
#print(bool())
print(bool(0))
print(bool(15))
print(bool(3.14))
print(bool(0.0))
print(bool(1+2j))
print(bool(0+0j))
print(bool(-1))
print(bool(False))
print(bool(True))
print(bool("Prashant"))
print(bool("prashant"))
#1. rstrip()===> To remove spaces at right hand side
# 2. lstrip()===> To spaces at left hand side
#3. strip()===> To remove the spaces both side
programming=input("Enter your programming Name:")
p_name=programming.strip()
if p_name=='Python':
    print(p_name)
elif p_name=='Java':
    print(p_name)
elif p_name=="Cpp":
    print(p_name)
else:
    print("Wrong programming name")

x=['A','B','C']
y=['A','B','C']
z=[1,2,3,4]
print(x==y)
print(x==z)
print(x !=z)

a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print(a+(b*c)/d)


for i in range(1,11):
    print(i*2,' ', i*3,' ', i*4,' ',i*5,' ',i*6,' ',i*7,' ',i*8,' ',i*9,' ',i*10)