Items = {'Idly': 50.0, 'Dosa': 60.0, 'Vada': 120.0, 'Puri': 100.0}
k=0
for i, j in Items.items():
    k=k+1
    print(k,'. ',i,'-',j)
Orders = {}
TbillAmt=0
ch='y'
while ch=='y':
    op=int(input('Enter your Choise: '))
    if op==1:
        itemname = 'Idly'
        cost = 50.0
    elif op==2:
        itemname = 'Dosa'
        cost = 60.0
    elif op==3:
        itemname = 'Vada'
        cost = 120.0
    elif op==4:
        itemname = 'Puri'
        cost = 100.0
    else:
        print('Invalid Choise')
        exit()
    qty = int(input('Enter your Quantity: '))
    billAmt = cost*qty
    TbillAmt=TbillAmt+billAmt
    print('Your Bill Ammount is: ',billAmt)
    Orders[itemname]=[cost,qty,billAmt]
    ch=input('Do you want to add more(y/n): ')
Bill=['Sl no.','Item Name','Cost','Qty','Amount']
for i in Bill:
    print(i,end='\t')
print()
m=0
for i,j in Orders.items():
    m=m+1
    print(m,'.','\t',i,'\t',end='\t')
    for k in j:
        print(k,end='\t')
    print()
print('--------------------------------------------------')
print('\t','Total Bill is','\t','\t','      ',TbillAmt)
print('--------------------------------------------------')