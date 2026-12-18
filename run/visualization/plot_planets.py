import numpy as np
import matplotlib.pyplot as plt

# Reading data
data = np.loadtxt("run/output.dat")

# Time
time = data[:,0]

# Positions
sun_x = data[:,1]
sun_y = data[:,2]
mercury_x = data[:,4]
mercury_y = data[:,5]
venus_x = data[:,7]
venus_y = data[:,8]
earth_x = data[:,10]
earth_y = data[:,11]
mars_x = data[:,13]
mars_y = data[:,14]
jupiter_x = data[:,16]
jupiter_y = data[:,17]
saturn_x = data[:,19]
saturn_y = data[:,20]
uranus_x = data[:,22]
uranus_y = data[:,23]
neptune_x = data[:,25]
neptune_y = data[:,26]

# Converting positions from meters to AU
AU = 1.496e11

sun_x /= AU
sun_y /= AU
mercury_x /= AU
mercury_y /= AU
venus_x /= AU
venus_y /= AU
earth_x /= AU
earth_y /= AU
mars_x /= AU
mars_y /= AU
jupiter_x /= AU
jupiter_y /= AU
saturn_x /= AU
saturn_y /= AU
uranus_x /= AU
uranus_y /= AU
neptune_x /= AU
neptune_y /= AU


# Creating two plots
plt.style.use("dark_background")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Plotting the orbits of the Sun and planets
ax1.plot(sun_x, sun_y, label="Sun", color="gold")
ax1.plot(sun_x[0], sun_y[0], color="gold", marker="o", markersize=20)  # Starting position of the Sun
ax1.plot(mercury_x, mercury_y, label="Mercury", color="gray")
ax1.plot(mercury_x[0], mercury_y[0], color="gray", marker="o", markersize=4)  # Starting position of Mercury
ax1.plot(venus_x, venus_y, label="Venus", color="orange")
ax1.plot(venus_x[0], venus_y[0], color="orange", marker="o", markersize=4)  # Starting position of Venus
ax1.plot(earth_x, earth_y, label="Earth", color="blue")
ax1.plot(earth_x[0], earth_y[0], color="blue", marker="o", markersize=4)  # Starting position of Earth
ax1.plot(mars_x, mars_y, label="Mars", color="red")
ax1.plot(mars_x[0], mars_y[0], color="red", marker="o", markersize=4)  # Starting position of Mars
ax1.plot(jupiter_x, jupiter_y, label="Jupiter", color="orange")
ax1.plot(jupiter_x[0], jupiter_y[0], color="orange", marker="o", markersize=8)  # Starting position of Jupiter
ax1.plot(saturn_x, saturn_y, label="Saturn", color="yellow")
ax1.plot(saturn_x[0], saturn_y[0], color="yellow", marker="o", markersize=6)  # Starting position of Saturn
ax1.plot(uranus_x, uranus_y, label="Uranus", color="lightblue")
ax1.plot(uranus_x[0], uranus_y[0], color="lightblue", marker="o", markersize=4)  # Starting position of Uranus
ax1.plot(neptune_x, neptune_y, label="Neptune", color="blue")
ax1.plot(neptune_x[0], neptune_y[0], color="blue", marker="o", markersize=4)  # Starting position of Neptune

ax1.set_title("Orbits of the Sun and Planets")
ax1.set_xlabel("x (AU)")
ax1.set_ylabel("y (AU)")
ax1.axis("equal")
ax1.legend(loc="upper left", fontsize=8)
ax1.grid()

# Plotting the inner planets (Mercury, Venus, Earth, Mars)
ax2.plot(sun_x, sun_y, label="Sun", color="gold")
ax2.plot(sun_x[0], sun_y[0], color="gold", marker="o", markersize=20)  # Starting position of the Sun
ax2.plot(mercury_x, mercury_y, label="Mercury", color="gray")
ax2.plot(mercury_x[0], mercury_y[0], color="gray", marker="o", markersize=4)  # Starting position of Mercury
ax2.plot(venus_x, venus_y, label="Venus", color="orange")
ax2.plot(venus_x[0], venus_y[0], color="orange", marker="o", markersize=4)  # Starting position of Venus
ax2.plot(earth_x, earth_y, label="Earth", color="blue")
ax2.plot(earth_x[0], earth_y[0], color="blue", marker="o", markersize=4)  # Starting position of Earth
ax2.plot(mars_x, mars_y, label="Mars", color="red")
ax2.plot(mars_x[0], mars_y[0], color="red", marker="o", markersize=4)  # Starting position of Mars

ax2.set_title("Inner Planets")
ax2.set_xlabel("x (AU)")
ax2.set_ylabel("y (AU)")
ax2.axis("equal")
ax2.legend()
ax2.grid()

plt.tight_layout()

# Saving the figure
plt.savefig("run/visualization/planets.png", dpi=300)


