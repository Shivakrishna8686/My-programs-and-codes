order = ['Idly','Vada','Puri']
itemname = input('Enter item name to Modify: ')
if itemname in order:
    i = order.index(itemname)
    newitemname = input('Enter new itemname: ')
    order[i] = newitemname
    print('New order is: ',order)
else:
    print('Sorry...! Your item is not Available in you order list')
    print('Your order is: ',order)