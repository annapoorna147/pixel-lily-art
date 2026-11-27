import numpy as np
import matplotlib.pyplot as plt


def petal(angle_deg, tilt_deg=35, length=1.5, curl=0.8):
    """Return X, Y, Z for one petal, tilted up and rotated around the centre."""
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
    """A curved stalk that arcs outward, with a dark anther at the tip."""
    t = np.linspace(0, 1, 30)
    r = reach * t**1.5                    # drifts outward as it rises
    z = height * t - 0.15 * t**2          # rises, easing off at the top
    a = np.radians(angle_deg)
    x, y = r * np.cos(a), r * np.sin(a)
    ax.plot(x, y, z, color="#9ccc65", linewidth=1.8)
    ax.scatter(x[-1], y[-1], z[-1], color="#8b3a1a", s=45)


def pistil(ax, height=1.25):
    """One taller central stalk with a light stigma on top."""
    t = np.linspace(0, 1, 30)
    x = 0.12 * t**2
    z = height * t
    ax.plot(x, 0 * t, z, color="#7cb342", linewidth=3)
    ax.scatter(x[-1], 0, z[-1], color="#dcedc8", s=70, edgecolor="#7cb342")


fig = plt.figure(figsize=(7, 7))
ax = fig.add_subplot(111, projection="3d")

# Outer petals
for k in range(3):
    X, Y, Z = petal(angle_deg=k * 120, tilt_deg=30)
    ax.plot_surface(X, Y, Z, color="#ffc4de", edgecolor="#e07aa8",
                    linewidth=0.2, alpha=0.9)

# Inner petals
for k in range(3):
    X, Y, Z = petal(angle_deg=60 + k * 120, tilt_deg=50, length=1.3)
    ax.plot_surface(X, Y, Z, color="#ff9cc6", edgecolor="#d0608f",
                    linewidth=0.2, alpha=0.9)

# Six stamens, spaced 60 degrees apart
for k in range(6):
    stamen(ax, angle_deg=30 + k * 60)

# One pistil in the middle
pistil(ax)

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(0, 2)
ax.set_box_aspect((1, 1, 0.7))
ax.set_title("Step 3: stamens and pistil")
plt.show()
