import matplotlib.pyplot as plt
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
laptops = [200, 250, 220, 280, 300]
pendrives = [150, 180, 160, 200, 220]
mobiles = [300, 350, 370, 400, 450]
plt.plot(months, laptops, marker='o', label='Laptops')
plt.plot(months, pendrives, marker='s', label='Pendrives')
plt.plot(months, mobiles, marker='^', label='Mobiles')
plt.xlabel('Months')
plt.ylabel('Sales(Units)')
plt.title('Product Sales Trend over 5 Months')
plt.legend()
plt.grid(True)
plt.show()