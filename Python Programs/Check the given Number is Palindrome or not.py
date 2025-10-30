rev=0
n=int(input('Enter any NumberL: '))
m=n
while n>0:
    r=n%10
    n=n//10
    rev=rev*10+r
if rev==m:
    print('The given number is a Palindrome')
else:
    print('The given number is not a Palindrome')