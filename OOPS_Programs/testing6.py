class SBI:
    def __init__(self):
        print("Services from SBI")
class credit_card(SBI):
    def __init__(self):
        print("Services from Credit Card")
class ATM(credit_card,SBI):
    def __init__(self):
        print("Services from ATM")
c1 = ATM()