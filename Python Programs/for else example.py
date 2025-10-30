# W.a.p. to read Hall Ticket Number then check Student is PASS/FAIL

PassHTN = [1122,2232,1256,1157,1278,1632]
HTN = int(input('Enter your HTN: '))
for i in PassHTN:
    if (i==HTN):
        print('PASS')
        break
else:
    print('FAIL')

#W.a.p. to check given number is Prime Number or Not
    #Note: Except 1 and itself if any number is divisible then it is Not a Prime Number

n=int(input('Enter any Number: '))
count=0
for i in range(2,n):
    if n%i==0:
        print('Given number is Not a Prime Number')
        break
else:
    print('The given number is a Prime Number')