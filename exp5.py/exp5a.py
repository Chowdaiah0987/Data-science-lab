import matplotlib.pyplot as plt
x = [2, 4, 6, 8]
y = [15, 25, 35, 45]
plt.plot(x, y)
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.savefig("line_plot.png")
plt.show()