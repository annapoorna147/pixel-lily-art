import numpy as np
import matplotlib.pyplot as plt


def petal(angle_deg, tilt_deg=35, length=1.5, curl=0.8):
    u = np.linspace(0, 1, 40)
    v = np.linspace(-1, 1, 20)
    U, V = np.meshgrid(u, v)
    width = 0.45 * np.sin(np.pi * U**0.8)
    x = U * length
    y = V * width
    z = curl * U**2 - 0.3 * y**2
    t = np.radians(tilt_deg)
    x2 = x * np.cos(t) - z * np.sin(t)
    z2 = x * np.sin(t) + z * np.cos(t)
    a = np.radians(angle_deg)
    X = x2 * np.cos(a) - y * np.sin(a)
    Y = x2 * np.sin(a) + y * np.cos(a)
    return X, Y, z2


def stamen(ax, angle_deg, reach=0.55, height=1.0):
    t = np.linspace(0, 1, 30)
    r = reach * t**1.5
    z = height * t - 0.15 * t**2
    a = np.radians(angle_deg)
    x, y = r * np.cos(a), r * np.sin(a)
    ax.plot(x, y, z, color="#9ccc65", linewidth=1.8)
    ax.scatter(x[-1], y[-1], z[-1], color="#8b3a1a", s=45)


def pistil(ax, height=1.25):
    t = np.linspace(0, 1, 30)
    x = 0.12 * t**2
    z = height * t
    ax.plot(x, 0 * t, z, color="#7cb342", linewidth=3)
    ax.scatter(x[-1], 0, z[-1], color="#dcedc8", s=70, edgecolor="#7cb342")


def stem(ax, length=3.0):
    z = np.linspace(0, -length, 40)
    ax.plot(0 * z, 0 * z, z, color="#558b2f", linewidth=6, solid_capstyle="round")


def leaf(ax, z_attach, angle_deg, length=1.6, max_width=0.22):
    u = np.linspace(0, 1, 40)
    v = np.linspace(-1, 1, 12)
    U, V = np.meshgrid(u, v)
    width = max_width * np.sin(np.pi * U**0.7)
    x = U * length
    y = V * width
    z = 0.6 * U - 0.7 * U**2 + 0.15 * y**2
    a = np.radians(angle_deg)
    X = x * np.cos(a) - y * np.sin(a)
    Y = x * np.sin(a) + y * np.cos(a)
    Z = z + z_attach
    ax.plot_surface(X, Y, Z, color="#7cb342", edgecolor="#33691e",
                    linewidth=0.2, alpha=0.95)


fig = plt.figure(figsize=(7, 9))
ax = fig.add_subplot(111, projection="3d")

for k in range(3):
    X, Y, Z = petal(angle_deg=k * 120, tilt_deg=30)
    ax.plot_surface(X, Y, Z, color="#ffc4de", edgecolor="#e07aa8",
                    linewidth=0.2, alpha=0.9)
for k in range(3):
    X, Y, Z = petal(angle_deg=60 + k * 120, tilt_deg=50, length=1.3)
    ax.plot_surface(X, Y, Z, color="#ff9cc6", edgecolor="#d0608f",
                    linewidth=0.2, alpha=0.9)
for k in range(6):
    stamen(ax, angle_deg=30 + k * 60)
pistil(ax)

stem(ax)
leaf(ax, z_attach=-0.9, angle_deg=40)
leaf(ax, z_attach=-1.5, angle_deg=165, length=1.8)
leaf(ax, z_attach=-2.1, angle_deg=285, length=1.5)

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(-3, 2)
ax.set_box_aspect((1, 1, 1.6))
ax.set_title("Step 4: stem and leaves")
plt.show()
