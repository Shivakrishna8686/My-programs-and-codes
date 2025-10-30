a = input('Enter any string: ')
v = 'aeiiou'
b = set()
c= []
for i in a:
    if i in v and i not in b:
        b.add(i)
        c.append(i)
        c.sort()
print(c)