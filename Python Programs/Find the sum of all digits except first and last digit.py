sum=0
n=int(input('Enter any Number: '))
n=n//10
while n>0:
    r=n%10
    n=n//10
    sum=sum+r
sum=sum-r
print('The sum of all digits except first and last digit of given number is: ',sum)

# or

sum=0
n=int(input('Enter any Number: '))
n=n//10
while n>9:
    r=n%10
    n=n//10
    sum=sum+r
print('The sum of all digits except first and last digit of given number is: ',sum)