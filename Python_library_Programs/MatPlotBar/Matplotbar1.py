from cProfile import label
import matplotlib.pyplot as plt
import numpy as np
areas = ['Hyderabad','bangalore','Vijayawada']
venkat = [400,350,300]
vishnu = [380,370,320]
pavana = [420,360,310]
x = np.arange(len(areas))
width = 0.25
plt.bar(x - width, venkat, width, label='Venkat')
plt.bar(x, vishnu, width, label='Vishnu')
plt.bar(x + width, pavana, width, label='Pavana')
plt.xlabel('Areas')
plt.ylabel('Sales(Units)')
plt.title('Sales by Representatives in Different Areas')
plt.xticks(x, areas)
plt.legend()
plt.show()