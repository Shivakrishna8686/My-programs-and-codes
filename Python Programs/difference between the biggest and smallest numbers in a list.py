a=(10,20,30,40,50)
biggest=a[0]
smallest=a[0]
for i in a:
    if i>biggest:
        biggest=i
print('The Biggest Number is : ',biggest)
for i in a:
    if i<smallest:
        smallest=i
print('The Smallest Number is: ',smallest)
sub=biggest-smallest
print('The Difference between the Biggest and Smallest Numbers is:',sub)