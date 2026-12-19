import sys
import numpy as np

DAY = 86400.0

# Reading input arguments
inputfile = sys.argv[1]
outputfile = sys.argv[2] if len(sys.argv) > 2 else "run/output.dat"

with open(inputfile) as f:
    lines = [line.split() for line in f]
n = int(lines[1][0])
names = [lines[5 + i][0] for i in range(n)]

data = np.loadtxt(outputfile)
t = data[:, 0]
pos = data[:, 1:].reshape(len(t), n, 3)

print(f"Simulated time: {t[-1] / DAY:.1f} days")
print(f"{'body':<10}{'period (days)':>15}{'revolutions':>13}")

for i in range(1, n):                     
    rel = pos[:, i, :2] - pos[:, 0, :2]    
    ang = np.unwrap(np.arctan2(rel[:, 1], rel[:, 0]))
    ang = ang - ang[0]
    revs = ang[-1] / (2 * np.pi)
    idx = np.argmax(ang >= 2 * np.pi)
    if ang[idx] >= 2 * np.pi:
        t1, t2 = t[idx - 1], t[idx]
        a1, a2 = ang[idx - 1], ang[idx]
        p = (t1 + (2 * np.pi - a1) * (t2 - t1) / (a2 - a1)) / DAY
        print(f"{names[i]:<10}{p:15.2f}{revs:13.4f}")
    else:
        print(f"{names[i]:<10}{'too short':>15}{revs:13.4f}")