class google:
    def Hr(self):
        self.a = 2
        print(self.a)
class yahoo(google):
    super().Hr()
    def developer(self):
        self.b = 4
        print(self.b)
class mozilla(yahoo):
    super().developer()
    def __init__(self):
        c = self.a + self.b
        print(c)
t1 = mozilla()
t1.Hr()
t1.developer()
#output ERROR#