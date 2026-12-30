def func(value, values):
    var = 1
    values[0] = 44
t = 3
v = [1, 2, 3]
func(t, v)
print(t, v[0]) # in the list argument is passed not address

arr = [[1, 2, 3, 4],
       [4, 5, 6, 7],
       [8, 9, 10, 11],
       [12, 13, 14, 15]]
for i in range(0, 4):
    print(arr[i].pop()) #it is the outer array so its only focus on row and i=0 < 4 executed then it check for 1,2,3 and (0,4)in which 4 is the range 

def f(i, values = []):
    values.append(i)
    print(values)
    #return values
f(1)#calling function
f(2)
f(3)

arr = [1, 2, 3, 4, 5,6]
for i in range(1, 6): #i=1 # first loop for input
    arr[i - 1] = arr[i] #[2,3,4,5,6]
for i in range(0, 6):# for the output
    print(arr[i], end = " ")#[2,3,4,5,6,6]
