fruit={}
def addone(index):
    if index in fruit:
        fruit[index]+=1
    else:
        fruit[index]=1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))
#3 bcz there are 3 different keys Apple,Banana,apple


arr ={}
arr[1]=1
arr['1']=2
arr[1]+=1
print(arr)
sum = 0
for k in arr:
     sum+=arr[k]
print(sum)
#{1: 2, '1': 2} total=4 bcz


my_dict = {} #{}
my_dict[1]=1
my_dict['1']=2
my_dict[1.0]=4
sum=0
for k in my_dict:
    sum+=my_dict[k]
print(sum)
#7 bcz


my_dict = {}
my_dict[(1,2,4)]=8
my_dict[(4,2,1)]=10
my_dict[(1,2)]=12
sum=0
for k in my_dict:
    sum+=my_dict[k]
print(sum)
print(my_dict)
#30 {(1, 2, 4): 8, (4, 2, 1): 10, (1, 2): 12} bcz 


dict={'c':97,'a':96,'b':98}
for _ in sorted(dict):
    print(dict[_])
#96 98 97 key wise sorting


#Note= id function is used to return the address
var=23
pi=3.14
name='riya'
status=True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))
#140732967253816 2103042160496 2103046256848 140732966357760


math=50
chem=50
phy=50
english=60
print(id(math))
print(id(chem))
print(id(phy))
print(id(english))
#140732967254680 140732967254680 140732967254680 140732967255000

print(int("4"))
print(int(True))
print(int(3.14))
print(int('4.22')) #ValueError: invalid literal for int() with base 10: '4.22'

print(int("4"))