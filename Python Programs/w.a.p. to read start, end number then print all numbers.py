a=int(input('Enter First Number: '))
b=int(input('Enter Last Number : '))
if a<b:
    for i in range(a,b+1):
        print(i,end=' ')
else:
    for i in range(a,b-1,-1):
        print(i,end=' ')