n=int(input('Enter any Number: '))
print('Even numbers are : ')
for i in range(1,n+1):
    if i%2==0:
        print(i,end=' ')
print('\n')
print('Odd numbers are  : ')
for i in range(1,n+1):
    if i%2==1:
        print(i,end=' ')
print('\n')
print('The Prime Numbers are: ')
for m in range(1,n+1):
    c=0
    for n in range(1,m+1):
        if m%n==0:
            c=c+1
    if c==2:
        print(n,end=' ')