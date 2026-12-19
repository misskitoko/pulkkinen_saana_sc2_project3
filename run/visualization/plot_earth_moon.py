import numpy as np
import matplotlib.pyplot as plt

# Reading data
data = np.loadtxt("run/output.dat")

# Time
time = data[:,0]

# Positions of the Earth
earth_x = data[:,1]
earth_y = data[:,2]

# Positions of the Moon
moon_x = data[:,4]
moon_y = data[:,5]

# Converting positions from meters to AU
AU = 1.496e11

earth_x /= AU
earth_y /= AU
moon_x /= AU
moon_y /= AU

# Creating two plots
plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

# Plotting the orbits of Earth and Moon
plt.plot(earth_x, earth_y, label="Earth", color="blue")
plt.plot(earth_x[0], earth_y[0], color="blue", marker="o", markersize=20)  # Starting position of Earth
plt.plot(moon_x, moon_y, label="Moon", color="gray")
plt.plot(moon_x[0], moon_y[0], color="gray", marker="o", markersize=8)

plt.title("Orbits of Earth and Moon")
plt.xlabel("x (AU)")
plt.ylabel("y (AU)")
plt.axis("equal")
plt.legend()
plt.grid()


plt.tight_layout()

# Saving the figure
plt.savefig("run/visualization/earth_moon.png", dpi=300)