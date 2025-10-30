rev=0
n=int(input('Enter any Number: '))
while n>0:
    r=n%10
    n=n//10
    rev=rev*10+r
print('The Reverse of given number is: ',rev)