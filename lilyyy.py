

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')

# Draw six curved petals
u = np.linspace(0, 1, 50)
v = np.linspace(-1, 1, 35)
U, V = np.meshgrid(u, v)

for i in range(6):
    angle = i * np.pi / 3

    length = 1.8
    width = 0.5 * np.sin(np.pi * U) * (0.8 + 0.2 * U)

    X = length * U * np.cos(angle) - width * V * np.sin(angle)
    Y = length * U * np.sin(angle) + width * V * np.cos(angle)
    Z = 0.15 + 0.5 * U**2 + 0.22 * V**2

    # Pink to white colour gradient
    colors = cm.RdPu(0.35 + 0.5 * U)

    ax.plot_surface(
        X, Y, Z,
        facecolors=colors,
        shade=True,
        linewidth=0,
        antialiased=True
    )

# Green stem
z = np.linspace(-2.5, 0.2, 100)
ax.plot(
    0.05 * np.sin(z),
    0.05 * np.cos(z),
    z,
    color='darkgreen',
    linewidth=7
)

# Green leaves
for angle in [2.5, 5.5]:
    t = np.linspace(0, 1, 40)
    x = 1.1 * t * np.cos(angle)
    y = 1.1 * t * np.sin(angle)
    z = -1.8 + 0.4 * np.sin(np.pi * t)

    ax.plot(x, y, z, color='forestgreen', linewidth=5)

    # Leaf surface
    w = np.linspace(-1, 1, 20)
    T, W = np.meshgrid(t, w)

    L = 1.1
    width = 0.25 * np.sin(np.pi * T)

    X = L * T * np.cos(angle) - width * W * np.sin(angle)
    Y = L * T * np.sin(angle) + width * W * np.cos(angle)
    Z = -1.8 + 0.4 * np.sin(np.pi * T) + 0.08 * (1-W**2)

    ax.plot_surface(
        X, Y, Z,
        color='forestgreen',
        shade=True
    )

# Yellow centre
ax.scatter(0, 0, 0.4, color='yellow', s=180)

# Stamens and anthers
for i in range(6):
    angle = i * np.pi / 3
    x = 0.75 * np.cos(angle)
    y = 0.75 * np.sin(angle)

    ax.plot(
        [0, x], [0, y], [0.4, 1.0],
        color='yellowgreen',
        linewidth=3
    )

    ax.scatter(
        x, y, 1.0,
        color='orangered',
        s=100
    )

# Final appearance

ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-2.5, 1.5)

ax.set_box_aspect([1, 1, 1])
ax.axis('off')
ax.view_init(elev=25, azim=40)

plt.show()

