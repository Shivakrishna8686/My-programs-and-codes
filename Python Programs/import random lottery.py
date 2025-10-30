import random
Start = 'S'
points=0
while Start=='S':
    a=random.randint(1,10)
    b=random.randint(1,10)
    print(a)
    print(b)
    c=a*b
    res=int(input('Enter the product of these numbers: '))
    if res==c:
        points+=10
        print('You got ',points)
        continue
    else:
        print('Wrong answer you lost')
    exit()