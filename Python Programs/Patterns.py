for r in range(1,6):
    for c in range(1,6):
        print('*',end='  ')
    print()
print()

#number Patterns

k=1
for r in range(1,6):
    for c in range(1,6):
        print(k, end='  ')
    k=k+1
    print()
print()

#Symbols patterns with multiple symbols

for r in range(1,6):
    for c in range(1,6):
        if r%2==1:
            print('*',end='  ')
        else:
            print('$',end='  ')
    print()
print()

#symbol pattern with symbols adjacent to eachother

for r in range(1,6):
    for c in range(1,6):
        if c%2==1:
            print('*',end='  ')
        else:
            print('$',end='  ')
    print()
print()

#print A B C D in a pattern

for r in range(1,5):
    for c in range(1,5):
        print(chr(c+64),end='  ')
    print()
print()

#print in sloped pattern of column values

for r in range(1,6):
    for c in range(1,r+1):
        print(c,end='  ')
    print()
print()

#print in sloped but row values

for r in range(1,6):
    for c in range(1,r+1):
        print(r,end='  ')
    print()
print()

#print in sloped but from 6 to 1 values

for r in range(6,0,-1):
    for c in range(6,r-1,-1):
        print(c,end='  ')
    print()
print()

#print in reverse inclined slope

for r in range(1,7):
    for c in range(6,r-1,-1):
        print(c,end='  ')
    print()
print()

#

for r in range(1,6):
    for c in range(1,2):
        print(r,end='  ')
    print()
print()