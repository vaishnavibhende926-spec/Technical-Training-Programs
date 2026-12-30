A=[0,1,0,3,12]
for i in A: i=2 #[1,2,12,0,0]
if i==0: #i!=0
        A.remove(i)
        A.append(i)
print(A)

A=[1,1,0,1,1,1,0,1,1,1,1]
for i in A:
      if i==0: 
             count=A.count(i)
print(count)