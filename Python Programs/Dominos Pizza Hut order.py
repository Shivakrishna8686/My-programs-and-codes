print('Menu')
print('1. Pizza')
print('2. Breadsticks')
print('3. Pasta')
print('4. Burger')
print('5. Cake')
print('6. Chips')
order = []
add='y'
Modify='y'
while add=='y':
    ch = int(input('Enter your choise: '))
    if ch==1:
        itemname = 'Pizza'
        order.append(itemname)
    elif ch==2:
        itemname = 'Breadsticks'
        order.append(itemname)
    elif ch==3:
        itemname = 'Pasta'
        order.append(itemname)
    elif ch==4:
        itemname='Burger'
        order.append(itemname)
    elif ch==5:
        itemname='Cake'
        order.append(itemname)
    elif ch==6:
        itemname='Chips'
        order.append(itemname)
    else:
        print('Invalid Choice')
        exit()
    add=input('Do you want to add item(y/n): ')
print('Your order is: ',order)
Modify = input('Do you want to modify order(y/n): ')
while Modify=='y':
    print('1. Add item')
    print('2. Delete item')
    print('3. Modify item')
    mod=int(input('How would you want to modify your order: '))
    if mod==1:
        print('These Items can be added')
        print('1. Pizza')
        print('2. Breadsticks')
        print('3. Pasta')
        print('4. Burger')
        print('5. Cake')
        print('6. Chips')
        add='y'
        while add=='y':
            ch = int(input('Enter your choise: '))
            if ch==1:
                itemname = 'Pizza'
                order.append(itemname)
            elif ch==2:
                itemname = 'Breadsticks'
                order.append(itemname)
            elif ch==3:
                itemname = 'Pasta'
                order.append(itemname)
            elif ch==4:
                itemname='Burger'
                order.append(itemname)
            elif ch==5:
                itemname='Cake'
                order.append(itemname)
            elif ch==6:
                itemname='Chips'
                order.append(itemname)
            add=input('Do you want to add more items (y/n): ')
        print('Your New order is: ',order)
        break
    elif mod==2:
        itemname = input('Enter item name to delete: ')
        if itemname in order:
            order.remove(itemname)
            print(itemname,'deleted from your order')
            print('New order is: ',order)
        else:
            print('Sorry...! Item is not Available in you order list')
            print('Your order is: ',order)
        break
    elif mod==3:
        itemname = input('Enter item name to Modify: ')
        if itemname in order:
            i = order.index(itemname)
            newitemname = input('Enter new item: ')
            order[i] = newitemname
            print('Your order updated New order is: ',order)
        else:
            print('Sorry item is not available')
        break
else:
    print('Your order is: ',order)
print('Thank you for your order Enjoy your Meal!')