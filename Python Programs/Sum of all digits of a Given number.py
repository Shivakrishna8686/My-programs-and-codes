sum=0
n=int(input('Enter any NumberL: '))
while n>0:
    r=n%10
    n=n//10
    sum=sum+r
print('The sum of all digits of given number is: ',sum)