import numpy as np
import matplotlib.pyplot as plt
overs = np.arange(1,11)
runs = [18,24,26,23,30,15,2,9,23,12]
plt.plot(overs,runs, color='r', marker='s')
plt.xlabel('Overs')
plt.ylabel('Runs')
plt.title('IND vs ENG')
plt.grid(True)
plt.show()