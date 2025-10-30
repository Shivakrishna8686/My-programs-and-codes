class google:
    def show(self):
        print('Google')
class yahoo(google):
    def display(self):
        print('Yahoo')
class mozilla(yahoo,google): #gives error when written google,yahoo#
    def register(self):
        print('Mozilla')
c1 = mozilla()
c1.show()
c1.display()
c1.register()