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

    # Tilt the petal upward
    t = np.radians(tilt_deg)
    x2 = x * np.cos(t) - z * np.sin(t)
    z2 = x * np.sin(t) + z * np.cos(t)

    # Spin it around the centre
    a = np.radians(angle_deg)
    X = x2 * np.cos(a) - y * np.sin(a)
    Y = x2 * np.sin(a) + y * np.cos(a)
    return X, Y, z2


fig = plt.figure(figsize=(7, 7))
ax = fig.add_subplot(111, projection="3d")

# Three outer petals
for k in range(3):
    X, Y, Z = petal(angle_deg=k * 120, tilt_deg=30)
    ax.plot_surface(X, Y, Z, color="#ffc4de", edgecolor="#e07aa8",
                    linewidth=0.2, alpha=0.95)

# Three inner petals
for k in range(3):
    X, Y, Z = petal(angle_deg=60 + k * 120, tilt_deg=50, length=1.3)
    ax.plot_surface(X, Y, Z, color="#ff9cc6", edgecolor="#d0608f",
                    linewidth=0.2, alpha=0.95)

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(0, 2)
ax.set_box_aspect((1, 1, 0.7))
ax.set_title("Step 2: one lily")
plt.show()
