print('1. Idly')
print('2. Dosa')
print('3. Vada')
print('4. Puri')
order = []
add='y'
while add=='y':
    ch = int(input('Enter your choise: '))
    if ch==1:
        itemname = 'Idly'
        order.append(itemname)
    elif ch==2:
        itemname = 'Dosa'
        order.append(itemname)
    elif ch==3:
        itemname = 'Vada'
        order.append(itemname)
    elif ch==4:
        itemname='Puri'
        order.append(itemname)
    add=input('Do you want to continue(y/n): ')
print('Your order is; ',order)