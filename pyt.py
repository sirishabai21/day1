a = int(input())
if a >= 18:
    if a > 50 :
        print("go to ground floor")
    else:
        print("go t0 first floor")
else:
    print("not eligible to vote")


a = (input("enter your name"))
if a[0]==a[len(a)-1]:
    print("lucky")
else:
    print("super lucky")


token = int(input())
brand = input()
if token == 10:
    print("chips")
elif token == 20:
    if brand == "m":
        print("maaja")
    elif brand == "S":
        print("sprite")
    else:
        print("inavalid brand")
else:
    print("invalid token")


n= (input("enter word"))
if n == n[::-1]:
    print("it is palindrome")
else:
    print("it is not palindrome")        


#for palindrome using for loop
n = input() #mad
r_str=""
for i in n:
    r_str=i+r_str 


#for palindrome using range
n=input() 
r_str=""
for i in range(len(n)-1, -1, -1):
    r_str += n[i]
print("is palindrome"if r_str == n else "not palindrome")


#palindrome using while loop
n = input()
is_palindrome = True
i=0
j=len(n)-1
while(i<=j):
    if n[i] == n[j]:
        i+=1
        j-=1
    else:
        is_palindrome = False
        break
print("is palindrome" if is_palindrome else "not palindrome")


n=int(input())
is_prime = True
for i in range(2,n):
    if n%i==0:
        is_prime = False 
print("is a prime" if is_prime else "not a prime")