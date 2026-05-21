import numpy as np
import matplotlib.pyplot as plt

N = 400
x = np.linspace(-2, 2, N)
y = np.linspace(-2, 2, N)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)

disk = np.exp((-(R - 1.0)**2 ) / 0.08)

# magnetic turbulence(filament-like noise)
rng = np.random.default_rng(1)
turbulence = rng.normal(0, 0.1, (N, N))

# polar jet structure(low density + outflow structure)

jet = np.exp(-(X**2 + Y**2) / 0.2 * np.abs(Y)> 0.5)

# combine 
image = disk + 0.3 * turbulence + 0.8 * jet

# blackhole shadow 
image[R < 0.15] = 0

plt.imshow(image, cmap = "inferno")
plt.title("Toy GRMHD-style blackhole environment")
plt.axis("off")
plt.show()

