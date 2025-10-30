print('Welcome To SBI')
accbal=int(input('Your Account Balance is: '))
WDamt=int(input('Enter Amount you want to Withdraw: '))
Fbal=accbal-WDamt
if Fbal>=5000:
    print('Your Remaining bal is: ',Fbal)
elif WDamt>accbal:
    print('Insufficient Funds')
    exit()    
else:
    print('Minimum Account Balance should be 5000 after Withdraw')
    exit()    
print('Thank you for Banking with SBI')