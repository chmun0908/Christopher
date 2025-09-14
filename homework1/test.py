import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 1000)
y = np.sin(x)

plt.plot(x, y)
plt.title("sin(x) vs x")
plt.xlabel("x")
plt.ylabel("y")
plt.plot()
plt.annotate("Local Maximum", xytext = (0.8, 0.25), xy=(np.pi/2, 1), arrowprops = {'facecolor':'red'})
plt.annotate("Local Minimum", xytext = (3*np.pi/2,-0.25),xy=(3*np.pi/2, -1), arrowprops = {'facecolor':'blue'})
plt.show()
