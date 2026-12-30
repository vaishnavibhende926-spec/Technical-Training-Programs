name ="vaishnavi"
print(name[:])
print(name[1:])
print(name[:-1])
print(name[0:6:2])
print(name[:5])
print(name[-2])

#for loop 
name = "vaishnavi"
for i in name:
    print(i, end=" ") #end is used to print the string on horizontal line

#WAP to remove duplicate character
name = "vaishnavi"
newname=""
for i in name:#0:v...
    if i not in newname:
        newname += i
print(newname)

#reversed string
name= "vaishnavi"
N = len(name)
#for(int ; condition ; inc/dec)
for i in range(N-1,-1,-1):
    print(name[i],end=" ")

#palindrom
name= "madam"
name="vaishnavi"
if name == name[::-1]:
    print("palindrome string")
else:
    print("not palindrome")

#count no. of vowels,no. of consonent
value="helloworld"
vowel = 0
consonent = 0
data =['a','e','i','o','u']
for i in value:
    if i in data:
        vowel += 1
    else:
        consonent +=1
print("vowel count=",vowel)
print("consonent count=",consonent)


v=['a','e','i','o','u']
w=input("Enter the word where we will search the vowels:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('found vowel=',found)
print('unique vowels',len(found),'from the given word=',w)


character = input("Enter the character and special symbol")
count=0
N=len(character)
for i in character:
    if not i.isalnum() and not i.isspace():
        count += 1
print("special character:", count)


s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())

#WAP to accept any one character and check that entered character is upper case,lower case,digit,special symbol and according to that display proper message
ch = input("Enter any single character: ")

if len(ch) != 1:
    print("Please enter only one character.")
elif ch.isupper():
    print("The entered character is an Uppercase letter.")
elif ch.islower():
    print("The entered character is a Lowercase letter.")
elif ch.isdigit():
    print("The entered character is a Digit.")
else:
    print("The entered character is a Special Symbol.")
