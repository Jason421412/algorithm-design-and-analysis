import numpy as np
import matplotlib.pyplot as plt

# define x values
x = np.linspace(-3, 3, 400)

# define function
y = np.abs(x**2 - 1)

# plot
plt.figure()
plt.plot(x, y)

# labels
plt.xlabel("x")
plt.ylabel("y")
plt.title("y = |x^2 - 1|")

# axes lines
plt.axhline(0)
plt.axvline(0)

# show
plt.show()