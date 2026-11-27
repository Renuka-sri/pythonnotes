#delete element
'''
t=(10,20,30,"renu",None)
pos=int(input("enter a number:"))
if pos>=len(t) or pos< 0:
    print("invalid")
else:
    f=t[0:pos:1]
    s=t[pos+1::]
    t=f+s
    print("tuple is :",t)'''

# insert an element num in  pos.
'''t=(10,20,30,"renu",None)
pos=int(input("enter a number:"))
num=int(input("enter ele")),
if pos<=len(t) or pos > 0:
    f=t[0:pos:]
    s=t[pos::]
    t=f+num+s
    print("tuple is :",t)'''
    

#insert an element num in  pos.
'''
t=(10,20,30,"renu",None)
pos=int(input("enter a number:"))
#1 num=int(input("enter ele")),
#2 num=int(input("enter ele:"))]
num = int(input("enter ele:"))
if pos<=len(t) and pos > 0:
    f=t[0:pos:]
    s=t[pos::]
    t=f+num+s
    print("tuple is :",t)
else:
    #1 t+=num
    #2 t= t+ tuple(num)
    t = t+ (num,)
    print(t)'''




#update an element num in  pos.

t=(10,20,30,"renu",None)
pos=int(input("enter a number:"))
num=int(input("enter a value:")),
if pos>=len(t) or pos< 0:
    print("invalid")
else:
    f=t[0:pos:1]
    s=t[pos+1::]
    t=f+num+s
    print("tuple is :",t)














    
