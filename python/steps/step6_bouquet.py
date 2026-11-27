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


def rotation_to(d):
    """Rotation matrix that turns the up direction (0,0,1) towards d."""
    d = d / np.linalg.norm(d)
    up = np.array([0.0, 0.0, 1.0])
    v = np.cross(up, d)
    c = np.dot(up, d)
    if np.linalg.norm(v) < 1e-9:
        return np.eye(3)
    vx = np.array([[0, -v[2], v[1]],
                   [v[2], 0, -v[0]],
                   [-v[1], v[0], 0]])
    return np.eye(3) + vx + vx @ vx * (1 / (1 + c))


def transform(x, y, z, R, P, scale):
    """Rotate, scale and move points. Works on arrays and single numbers."""
    shape = np.shape(x)
    pts = np.array([np.ravel(x), np.ravel(y), np.ravel(z)])
    out = scale * (R @ pts)
    return (out[0].reshape(shape) + P[0],
            out[1].reshape(shape) + P[1],
            out[2].reshape(shape) + P[2])


def lily_parts():
    """Build one upright lily at the origin: petals, lines, dots."""
    petals, lines, dots = [], [], []
    for k in range(3):
        X, Y, Z = petal(k * 120, 30)
        petals.append((X, Y, Z, "#ffc4de", "#e07aa8"))
    for k in range(3):
        X, Y, Z = petal(60 + k * 120, 50, 1.3)
        petals.append((X, Y, Z, "#ff9cc6", "#d0608f"))

    t = np.linspace(0, 1, 30)
    for k in range(6):
        a = np.radians(30 + k * 60)
        r = 0.55 * t**1.5
        z = t - 0.15 * t**2
        x, y = r * np.cos(a), r * np.sin(a)
        lines.append((x, y, z, "#9ccc65", 1.8))
        dots.append((x[-1], y[-1], z[-1], "#8b3a1a", 45))

    x = 0.12 * t**2
    z = 1.25 * t
    lines.append((x, 0 * t, z, "#7cb342", 3))
    dots.append((x[-1], 0.0, z[-1], "#dcedc8", 70))
    return petals, lines, dots


def draw_lily(ax, P, T, scale=0.7):
    """Place a lily at P, leaning along its stem, which runs down to T."""
    R = rotation_to(np.array(P) - np.array(T))
    petals, lines, dots = lily_parts()
    for X, Y, Z, face, edge in petals:
        X, Y, Z = transform(X, Y, Z, R, P, scale)
        ax.plot_surface(X, Y, Z, color=face, edgecolor=edge,
                        linewidth=0.2, alpha=0.9)
    for x, y, z, color, lw in lines:
        x, y, z = transform(x, y, z, R, P, scale)
        ax.plot(x, y, z, color=color, linewidth=lw)
    for x, y, z, color, s in dots:
        x, y, z = transform(x, y, z, R, P, scale)
        ax.scatter(x, y, z, color=color, s=s)
    # stem from the flower down to the tie point
    ax.plot([P[0], T[0]], [P[1], T[1]], [P[2], T[2]],
            color="#558b2f", linewidth=5, solid_capstyle="round")


import sys
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.animation import FuncAnimation


def draw_lily(ax, P, T, scale=0.7):
    """Same as step 5, but petals fade from pale base to a deeper tip."""
    R = rotation_to(np.array(P) - np.array(T))
    petals, lines, dots = lily_parts()
    for X, Y, Z, face, edge in petals:
        r = np.sqrt(X**2 + Y**2 + Z**2)
        cmap = LinearSegmentedColormap.from_list("petal", ["#fff5fa", face])
        colors = cmap(r / r.max())
        X, Y, Z = transform(X, Y, Z, R, P, scale)
        ax.plot_surface(X, Y, Z, facecolors=colors, edgecolor=edge,
                        linewidth=0.15, shade=True)
    for x, y, z, color, lw in lines:
        x, y, z = transform(x, y, z, R, P, scale)
        ax.plot(x, y, z, color=color, linewidth=lw)
    for x, y, z, color, s in dots:
        x, y, z = transform(x, y, z, R, P, scale)
        ax.scatter(x, y, z, color=color, s=s)
    ax.plot([P[0], T[0]], [P[1], T[1]], [P[2], T[2]],
            color="#558b2f", linewidth=5, solid_capstyle="round")


def leaf(ax, base, angle_deg, length=2.0, max_width=0.25):
    """A lance-shaped leaf that arches up from the stems, then droops."""
    u = np.linspace(0, 1, 40)
    v = np.linspace(-1, 1, 12)
    U, V = np.meshgrid(u, v)
    width = max_width * np.sin(np.pi * U**0.7)
    x = U * length
    y = V * width
    z = 1.2 * U - 0.9 * U**2 + 0.15 * y**2
    a = np.radians(angle_deg)
    X = x * np.cos(a) - y * np.sin(a) + base[0]
    Y = x * np.sin(a) + y * np.cos(a) + base[1]
    Z = z + base[2]
    ax.plot_surface(X, Y, Z, color="#7cb342", edgecolor="#33691e",
                    linewidth=0.2, shade=True)


fig = plt.figure(figsize=(8, 9))
fig.patch.set_facecolor("#fff8f3")
ax = fig.add_subplot(111, projection="3d")
ax.set_axis_off()

tie = (0.0, 0.0, -3.0)

# leaves first, so the flowers draw on top of them
for ang in (20, 110, 200, 290):
    leaf(ax, (0, 0, -2.5), ang)

flowers = [(-1.4, 0.3, 0.3), (1.3, 0.6, 0.0), (0.1, -1.4, 0.6)]
for P in flowers:
    draw_lily(ax, P, tie)

ax.plot([0, 0], [0, 0], [-3.0, -3.7], color="#558b2f",
        linewidth=9, solid_capstyle="round")
ax.scatter(0, 0, -2.7, color="#d81b60", s=260, marker="s")

ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_zlim(-3.8, 2.0)
ax.set_box_aspect((1, 1, 1.1))
ax.view_init(elev=15, azim=30)


def spin(frame):
    ax.view_init(elev=15 + 5 * np.sin(np.radians(frame * 3)),
                 azim=30 + frame * 3)
    return []


ani = FuncAnimation(fig, spin, frames=120, interval=50)

if "--save" in sys.argv:
    ani.save("bouquet.gif", writer="pillow", fps=20)
    print("saved bouquet.gif")
else:
    plt.show()
