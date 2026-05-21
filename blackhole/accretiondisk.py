import numpy as np
import matplotlib.pyplot as plt

# grid
N = 400
x = np.linspace(-2, 2, N)
y = np.linspace(-2, 2, N)
X, Y = np.meshgrid(x, y)

R = np.sqrt(X**2 + Y**2)
theta = np.arctan2(Y, X)

# fake accretion disk: bright ring + turbulence
disk = np.exp(-((R - 1.0)**2) / 0.05)

# spiral structure (infalling gas)
spiral = np.sin(6 * theta + 10 * R)

# combine + dim centre (blackhole shadow)

image = disk + spiral

image[R < 0.2] = 0

plt.imshow(image, cmap = "inferno")
plt.title("Simplified Blackhole Accretion Disks")
plt.axis("off")
plt.show()