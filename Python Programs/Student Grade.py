s1 = int(input('Enter Subject-1 Marks: '))
s2 = int(input('Enter Subject-2 Marks: '))
s3 = int(input('Enter Subject-3 Marks: '))
if(s1>=35 and s2>=35 and s3>=35):
    total = s1 + s2 + s3
    avg = total/3
    if(avg>=70):
        print('Grade-A')
    elif(avg<70 and avg>=60):
        print('Grade-B')
    elif(avg>=50 and avg<60):
        print('Grade-C')
    else:
        print('Grade-D')
else:
    print('Fail, Better Luck Next Time')