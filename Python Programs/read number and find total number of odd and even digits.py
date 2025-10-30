n=int(input('Enter any Number: '))
Ocount=0
Ecount=0
while n>0:
    r=n%10
    n=n//10
    if r%2!=0:
        Ocount=Ocount+1
    else:
        Ecount=Ecount+1
print('The total number of Odd digits are : ',Ocount)
print('The total number of Even digits are: ',Ecount)