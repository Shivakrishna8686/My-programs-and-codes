order = ['Idly','Vada','Puri']
itemname = input('Enter item name to remove: ')
if itemname in order:
    order.remove(itemname)
    print(itemname,'removed from your order')
    print('New order is: ',order)
else:
    print('Sorry...! Your item is not Available in you order list')
    print('Your order is: ',order)