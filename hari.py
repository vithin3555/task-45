''''#string and integer
word=input("enter word")
reverse=word[::-1]
if reverse==word:
    print("it is palindrome")
else:
    print("it is not palindrome")
#2
n=int(input("enter number"))
t=n
r=0
while t>0:
    d=t%10
    r=r*10+d
    t=t//10
    if r==n:
        print("it is palindrome")
    else:
        print("it is not palindrome")
'''
'''
n=int(input("enter a rows"))
for i in range(n):
    for j in range(i,n):
        print("",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
'''
'''#task 3
n=int(input("enter a number"))
t=n
sums=0
while t>0:
    d=t%10
    sums=sums+d
    t=t//10
    if n%sums==0:
        print("it is harzard")
    else:
        print( "not a harzard number")
'''
'''#task 4
n=int(input("enter a number"))
t=n
a=n
c=0
 while t>0:
     t//=10
     c+=1
 print(c)
 sums=0
 while a>0:
     d1=a%10
     sums+=d1**c
     a//=10
 if n==sums:
     print("it is a armstrong number")
 else:
     print("not a armstrong number")
'''
'''#task 5
n=int(input("enter a number"))
lim=int(n/2)+1
for i in range(2,lim):
    r=n%i
    if r==0
        print("it is a prime no")
    else:
        print("not a prime no")
'''
'''#task 6
n=int(input("enter a number"))
product=1
for i in range(1,n+1):
    product*=1
print(product)
'''
'''#task 7
for i in range(6):
    for j in range(6):
        if i==0 and j==0:
            print("@",end="")
        elif i==0 and j==2:
            print("@",end="")
        else:
            print(j,"",end="")
    
        print()
'''
'''#task 8
n=int(input("enter a number"))
a,b=0,1
print ("fibbbonci no")
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b
 '''
'''#task 9
def is_buzz_number(num):
    if num%10==7:
        return True
    else:
        return False
        print()
'''
#task 10






