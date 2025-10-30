import matplotlib.pyplot as plt
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
traffic = [120,100,50,60,200,350,400]
plt.plot(days, traffic, color='g', marker='o')
plt.xlabel('Week Days')
plt.ylabel('Website Visiters')
plt.title('Traffic Trend')
plt.grid(True)
plt.show()