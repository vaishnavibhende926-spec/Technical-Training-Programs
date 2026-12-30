a=[1,2,3,4,5]
print(a[3:0:-1])
#[4, 3, 2] bcz index 3 is 4 stop 1 before so ans 3 then -1 means 1 more before 3 is 2  then -1


def func(value,values): #[44,2,3]
    var=1
    values[0]=44
t=3
v=[1,2,3]
func(t,v)
print(t,v[0])
#3 44 bcz t=3 and v[0]=44 bcz v=[1,2,3] prints the reference addresses and it is already given as 44


arr =[[1,2,3,4],
      [4,5,6,7,],
      [8,9,10,11],
      [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())
#4 7 11 15 bcz pop removes the last element of the list and return it until the number is less than 4 then it stops and prints the last element


def f(i,values = []):
    values.append(1)
    print(values)
    #return values
f(1) # calling function
f(2)
f(3)
#[1] [1, 1] [1, 1, 1] bcz values are added at the end


arr = [1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1] = arr[i]
for i in range(0,6):
    print(arr[i],end = " ")
#2 3 4 5 6 6  bcz arr[i-1] means it is replaced by 2 and then lastly it will print again 6 bcz the last element is not replaced by any value so it will print 6 again


a = {(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])
#3 bcz


a = {'a':1,'b':2,'c':3}
print (a['a','b'])