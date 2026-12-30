a=[1,2,3,4,5,6,7,8,9]
a[::2]=10,20,30,40,50,60
print(a)
# ValueError bcz in a there is 8 numbers starting from index zero then in next code it doesnt contain the same number of elements.

#Q#
a=[1,2,3,4,5]
print(a[3:0:-1])