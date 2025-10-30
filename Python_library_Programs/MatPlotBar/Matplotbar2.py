from turtle import width
import numpy as np
import matplotlib.pyplot as plt
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
laptops = [200,250,220,280,300,350,400,420,300,450,300,100]
pendrives = [260,270,250,200,220,330,380,350,300,400,320,240]
mobiles = [390,360,370,310,500,380,420,330,350,450,300,440]
x = np.arange(len(months))
width = 0.25
plt.bar(x - width, laptops, width, label='Laptops')
plt.bar(x , pendrives, width, label='Pendrives')
plt.bar(x + width, mobiles, width, label='Mobiles')
plt.xlabel('Months')
plt.ylabel('Sales(Units)')
plt.title('Monthly Product Sales of Different Categories')
plt.xticks(x, months)
plt.legend()
plt.show()