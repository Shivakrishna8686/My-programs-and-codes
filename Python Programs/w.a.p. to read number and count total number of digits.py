n=int(input('Enter any Number: '))
count=0
while n>0:
    r=n%10
    n=n//10
    count=count+1
print('The total number of digits are: ',count)