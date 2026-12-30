#WAP to count the number of occurances of a substring in the given string
# s1 = input("Enter a string")
# s2 = input("Enter a substring")
# count = 0
# for i in range(len(s1)):
#      if s1[i:i+len(s2)] == s2:
#         count += 1

# print("Occurrences:", count)

#WAP to reverse each word in a string 
s = input("Enter a string: ")

words = s.split()
result = ""

for word in words:
    result += word[::-1] + " "

print(result.strip())