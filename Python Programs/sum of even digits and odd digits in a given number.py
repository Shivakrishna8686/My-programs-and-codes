n=int(input('Enter any Number: '))
Esum=0
Osum=0
while n>0:
    r=n%10
    n=n//10
    if r%2==0:
        Esum=Esum+r
    else:
        Osum=Osum+r
print('The sum of all Even digits is: ',Esum)
print('The sum of all Odd digits is : ',Osum)