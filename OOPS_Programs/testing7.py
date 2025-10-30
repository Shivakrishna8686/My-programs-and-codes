class RBI:
    def __init__(self):
        self.a = 2
        print(self.a)
class SBI(RBI):
    def s_show(self):
        self.b = self.a + 10
        print(self.b)
class credit_card:
    def c_show(self):
        c = self.a + self.b
        print(c)
        self.c = c
class ATM(SBI,credit_card):
    def show(self):
        print(self.c)
c1 = ATM()
c1.s_show()
c1.c_show()
c1.show()