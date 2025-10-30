n=int(input('Enter any Number: '))
print('The divisibles of 5 are: ')
for i in range(1,n+1):
    if i%5==0:
        print(i,end=' ')