import numpy as np
import matplotlib.pyplot as plt
x = np.random.rand(80)
y = np.random.rand(80)
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()