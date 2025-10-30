class google:
    def Hr(self):
        self.a = 2
        print(self.a)
class yahoo(google):
    def developer(self):
        super().Hr()
        self.b = 4
        print(self.b)
class mozilla(yahoo):
    def __init__(self):
        super().developer()
        c = self.a + self.b
        print(c)
t1 = mozilla()
t1.Hr()
t1.developer()