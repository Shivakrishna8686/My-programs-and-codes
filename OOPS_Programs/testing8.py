class RBI:
    def __init__(self):
        self.a = 2
        return self.a
class SBI(RBI):
    def s_show(self):
        self.b = self.a + 10
        print(self.b)
class credit_card(RBI):
    def c_show(self):
        c = self.a + self.b
        print(c)
        self.c = c
class ATM(credit_card):
    def show(self):
        print(self.c)
c1 = SBI()
c1.s_show()
c2 = ATM()
c2.c_show()
c2.show()
#output ERROR#