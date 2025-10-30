rev=0
sum=0
n=int(input('Enter any Number: '))
n=n//10
while n>0:
    r=n%10
    n=n//10
    rev=rev*10+r
n=rev//10
while n>0:
    r=n%10
    n=n//10
    sum+=r
print('The sum of all the digits except the 1st and last digit is: ',sum)