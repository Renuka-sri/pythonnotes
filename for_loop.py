'''
ls=[1,2,3,4,"renu"]
for i in ls:
    print(i)

ls=(1,2,4,6,7,"raju",9,"rani")
for i in ls:
    print(i)

for i in range(10):
    print(i)


for i in range(1,11):
    print(i)

print("=========================")
for i in range(1,10,2):
     print(i)
print("=========================")
for i in range(2,11,2):
     print(i)
print("=========================")
n=int(input("enter a number"))
for i in range(1,11):
     print(n,"x",i,"=",n*i)'''

'''sm=0
n=10
for i in range(n+1):
    sm+=i
print(sm)'''

'''
n=5
for i in range(1,n+1):
    if n%i==0:
        print(i)'''

'''n=5
sm=0
for i in range(1,n+1):
    if n%i==0:
        sm+=i
        print(i)
print(sm)'''

'''
n=5
cnt=0
for i in range(1,n+1):
    if n%i==0:
        cnt+=1
        print(i)
print("count is:",cnt)'''
 
'''
n=5
cnt=0
for i in range(1,n+1):
    if n%i==0:
        cnt+=1
        print(i)
print("count is:",cnt)
if cnt==2:
    print("prime")
else:
    print("not a prime")'''

'''n=5
for i in range(10,0,-1):
    print(n,"x",i,"=",i*n)
'''



#find the num of digits in a number
'''n=int(input("enter a number:"))
count=0
while n!=0:
     count+=1
     n=n//10
print(count)'''

#find the sum of first and last digit in the given number.
'''
n=int(input("enter a number:"))
sm=n%10
while n!=0:
    ls=n%10
    n=n//10
    if n!=0:
         n1=n
print(sm+n1)'''

'''
n=int(input("enter a number"))
sm=n%10
fst=str(n)
print(int(fst[0])+sm)'''

#armstrong or not
'''
n=int(input("enter a number"))
sm=0
temp=n
l=len(str(n))
while n!=0:
     ld=n%10
     sm=sm+ld**l
     n=n//10
print(sm) 

if sm==temp:
     print("armstrong")
else:

     print("not armstrong")'''
num=int(input("enter a number"))
sm=0

for i in range(1,num):
     if num%i==0:
          sm+=i
if num==sm:
     print("perfect nuber")
else:
     print("not a perfect number")





















