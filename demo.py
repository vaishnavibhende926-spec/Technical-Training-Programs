A=[1,2,2,1] #-------O(1)
B=[2,2] #--------------O(1)
C=[] #----------------O(1)
for i in B: #i=1-------------O(1)
    if i in A and i not in C: #--------------O(1)
      C.append(i) #--------------O(1)
print(C) #----------------O(1)


A=[0,1,0,3,12]
for i in A: i=2 #[1,2,12,0,0]
if i==0: #i!=0
        A.remove(i)
        A.append(i)
print(A)


A=[1,2,3]
B=[2,3,4]
C=[3,4,5]
for i in A:
        if i in B and i in C:
             print(i)