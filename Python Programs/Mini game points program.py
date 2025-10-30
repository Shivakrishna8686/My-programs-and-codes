import random as r

ans = 'correct'
points = 0
while ans == 'correct':
    a = r.randint(1,10)
    b = r.randint(1,10)
    print(a,b)
    c = a*b
    res = int(input('Enter the product for these two numbers: '))
    if res==c:
        points+=10
        ans = 'correct'
        print(ans,'answer you got 10 points!')
    else:
        ans = 'wrong'
        print(ans,'answer')
print('The total points you got are: ',points)
if points>=50:
    print('Great!')
elif points>=30:
    print('Good!')
elif points>=20:
    print('Average')
else:
    print('GO TO SCHOOL')