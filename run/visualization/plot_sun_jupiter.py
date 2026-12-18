import numpy as np
import matplotlib.pyplot as plt

# Reading data
data = np.loadtxt("run/output.dat")

# Time
time = data[:,0]

# Positions of the Sun
sun_x = data[:,1]
sun_y = data[:,2]

# Positions of Jupiter
jupiter_x = data[:,4]
jupiter_y = data[:,5]

# Converting positions from meters to AU
AU = 1.496e11

sun_x /= AU
sun_y /= AU 
jupiter_x /= AU
jupiter_y /= AU

# Creating two plots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Plotting the orbits of Sun and Jupiter
ax1.plot(sun_x, sun_y, label="Sun", color="gold")
ax1.plot(sun_x[0], sun_y[0], color="gold", marker="o", markersize=20)  # Starting position of the Sun
ax1.plot(jupiter_x, jupiter_y, label="Jupiter", color="orange")
ax1.plot(jupiter_x[0], jupiter_y[0], color="orange", marker="o", markersize=8)

ax1.set_title("Orbits of Sun and Jupiter")
ax1.set_xlabel("x (AU)")
ax1.set_ylabel("y (AU)")
ax1.axis("equal")
ax1.legend()
ax1.grid()

# Plotting the Sun´s motion
ax2.plot(sun_x, sun_y, color="gold")
ax2.plot(sun_x[0], sun_y[0], color="gold", marker="o", markersize=20)  # Starting position of the Sun

ax2.set_title("Orbit of the Sun")
ax2.set_xlabel("x (AU)")
ax2.set_ylabel("y (AU)")
ax2.axis("equal")
ax2.grid()

plt.tight_layout()

# Saving the figure
plt.savefig("run/visualization/sun_jupiter.png", dpi=300)