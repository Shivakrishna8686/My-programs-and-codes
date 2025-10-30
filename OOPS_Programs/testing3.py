class google:
    def Hr(self):
        a = 2
        print(a)
class yahoo(google):
    def developer(self):
        super().Hr()
        b = 4
        print(b)
class mozilla(yahoo):
    def __init__(self):
        super().developer()
        c = a + b
        print(c)
t1 = mozilla()
t1.Hr()
t1.developer()
#output LOGIC ERROR#