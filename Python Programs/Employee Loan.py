Annsal = int(input('Enter Employee Annual Salary: '))
Msal = Annsal/12
print('Employee Monthly Salary: ',Msal)
if(Msal>=30000):
    exp = int(input('Enter your Experience in years: '))
    if(exp>=2):
        Loan = int(input('Enter Loan Amount: '))
        Time = int(input('Enter Time period: '))
        ROI = 12.6
        print('Rate of Interest is:',ROI,'%')
        SI = (Loan*Time*ROI)/100
        Famt = Loan + SI
        EMI = Famt/(Time*12)
        print('Interest Amount is: ',SI)
        print('Final Amount is   : ',Famt)
        print('EMI is            : ',EMI)
    else:
        print('Sorry..! Your Application is Rejected due to Low Experience')
else:
    print('Sorry..! Your Salary is low to get Loan')