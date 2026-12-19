import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

AU = 1.496e11   # m

plt.style.use("dark_background")

# Reading input arguments
inputfile = sys.argv[1] if len(sys.argv) > 1 else "run/planets.dat"
limit = float(sys.argv[2]) if len(sys.argv) > 2 else None

# Reading names and n from the input file
with open(inputfile) as f:
    lines = [line.split() for line in f]

n = int(lines[1][0])
names = [lines[5 + i][0] for i in range(n)]

# Reading positions from the output file
data = np.loadtxt("run/output.dat")
t = data[:, 0]
pos = data[:, 1:].reshape(len(t), n, 3) / AU

# Setting up the plot
fig, ax = plt.subplots(figsize=(8, 8))

lim = limit if limit else 1.1 * np.abs(pos[:, :, :2]).max()

ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_aspect("equal")
ax.set_xlabel("x (AU)")
ax.set_ylabel("y (AU)")
ax.set_title("Orbits of the Sun and Planets")

# Colors
planet_colors = ["gold", "gray", "wheat", "royalblue", "red", "orange", "yellow", "lightblue", "blue"]
colors = [planet_colors[i % len(planet_colors)] for i in range(n)]

# Creating points and trails for each body
points = [ax.plot([], [], "o", color=colors[i], label=names[i])[0] for i in range(n)]
trails = [ax.plot([], [], "-", alpha=0.5, color=colors[i])[0] for i in range(n)]

title = ax.set_title("")
ax.legend(loc="upper right", fontsize=8)

# Updating function for animation
def update(frame):
    for i in range(n):
        points[i].set_data([pos[frame, i, 0]], [pos[frame, i, 1]])
        trails[i].set_data(pos[:frame + 1, i, 0], pos[:frame + 1, i, 1])
    title.set_text(f"t = {t[frame] / 86400:.0f} days")
    return points + trails + [title]

# Creating the animation
anim = FuncAnimation(fig, update, frames=len(t), interval=30)
# Saving the animation as a GIF
anim.save("run/visualization/planetorbits.gif", writer=PillowWriter(fps=30))

#plt.show()


