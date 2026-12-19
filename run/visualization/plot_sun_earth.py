import numpy as np
import matplotlib.pyplot as plt

# Reading data
data = np.loadtxt("run/output.dat")

# Time
time = data[:,0]

# Positions of the Sun
sun_x = data[:,1]
sun_y = data[:,2]

# Positions of Earth
earth_x = data[:,4]
earth_y = data[:,5]

# Converting positions from meters to AU
AU = 1.496e11

sun_x /= AU
sun_y /= AU 
earth_x /= AU
earth_y /= AU

# Creating two plots
plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

# Plotting the orbits of Sun and Earth
plt.plot(sun_x, sun_y, label="Sun", color="gold")
plt.plot(sun_x[0], sun_y[0], color="gold", marker="o", markersize=20)  # Starting position of the Sun
plt.plot(earth_x, earth_y, label="Earth", color="blue")
plt.plot(earth_x[0], earth_y[0], color="blue", marker="o", markersize=8)

plt.title("Orbits of Sun and Earth")
plt.xlabel("x (AU)")
plt.ylabel("y (AU)")
plt.axis("equal")
plt.legend()
plt.grid()


plt.tight_layout()

# Saving the figure
plt.savefig("run/visualization/sun_earth.png", dpi=300)