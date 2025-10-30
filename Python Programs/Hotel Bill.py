print('WELCOME TO MY HOTEL')
print('1. Idly = 50')
print('2. Dosa = 60')
print('3. Vada = 120')
print('4. Puri = 100')
ch = int(input('Enter your Choice: '))
if(ch==1):
    itemname = 'Idly'
    cost = 50
elif(ch==2):
    itemname = 'Dosa'
    cost = 60
elif(ch==3):
    itemname = 'Vada'
    cost = 120
elif(ch==4):
    itemname = 'Puri'
    cost = 100
else:
    print('Invalid Choice')
    exit()
print('Itemname is: ',itemname)
print('cost is: ',cost)
qty = int(input('Enter Quantity: '))
billAmt = cost*qty
print('Bill Amount is: ',billAmt)
Cgst=2.5
Sgst=2.5
CgstAmt=billAmt*Cgst/100
SgstAmt=billAmt*Sgst/100
print('Cgst(2.5%): ',CgstAmt)
print('Sgst(2.5%): ',SgstAmt)
Tbill=billAmt + CgstAmt + SgstAmt
print('Total Bill: ',Tbill)
Pamt=int(input('Paid Amount : '))
Bal=Pamt-Tbill
print('Balance is: ',Bal)    
print('Thank You and Enjoy your Meal')