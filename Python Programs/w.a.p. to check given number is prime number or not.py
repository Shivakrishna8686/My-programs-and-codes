n=int(input('Enter any Number: '))
c=0
for i in range(1,n+1):
    if n%i==0:
        c+=1
if c==2:
    print('The given Number is a Prime Number')
else:
    print('The given Number is Not a Prime Number')