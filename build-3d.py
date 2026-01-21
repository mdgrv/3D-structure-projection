# 3D House Projection

'''
Features:
- Units in cm → converted to meters
- Layers / faces for each element: floor, outer walls, inner wall, roof, doors, windows
- Matplotlib 3D projection (isometric + front)
- Guidance axes (X/Y/Z) and compass (N/E)
- Boolean-style visualization (doors/windows shown as separate solids)
- Parametric coordinates – easy to change house dimensions
'''

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# ----------------------------
# UNIT CONVERSION
# ----------------------------
CM = 0.01  # centimeters to meters

# ----------------------------
# EXAMPLE BUNGALOW DIMENSIONS (cm)
# ----------------------------
HOUSE_L = 900  # cm
HOUSE_W = 400  # cm
HOUSE_H = 350  # cm

WALL_THK = 20   # cm
SLAB_THK = 20   # cm
ROOF_THK = 20   # cm

DOOR_W, DOOR_H = 100, 210  # cm
WINDOW_W, WINDOW_H = 100, 120  # cm

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def cuboid_faces(x0, x1, y0, y1, z0, z1):
    """Create cuboid vertices and faces from bounding coordinates (in cm)"""
    x0, x1, y0, y1, z0, z1 = [v*CM for v in [x0, x1, y0, y1, z0, z1]]
    v = np.array([
        [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
        [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]
    ])
    faces = [
        [v[0],v[1],v[2],v[3]],  # bottom
        [v[4],v[5],v[6],v[7]],  # top
        [v[0],v[1],v[5],v[4]],  # front
        [v[2],v[3],v[7],v[6]],  # back
        [v[1],v[2],v[6],v[5]],  # right
        [v[0],v[3],v[7],v[4]]   # left
    ]
    return faces

def add_faces(ax, faces, color, alpha=0.6):
    poly = Poly3DCollection(faces, facecolors=color, edgecolors="black", linewidths=1, alpha=alpha)
    ax.add_collection3d(poly)

# ----------------------------
# CREATE HOUSE ELEMENTS
# ----------------------------
# Floor
floor = cuboid_faces(0, HOUSE_L, 0, HOUSE_W, 0, SLAB_THK)

# Outer walls (simple hollow frame by combining 4 walls)
walls = []
# South
walls += cuboid_faces(0, HOUSE_L, 0, WALL_THK, SLAB_THK, SLAB_THK+HOUSE_H)
# North
walls += cuboid_faces(0, HOUSE_L, HOUSE_W-WALL_THK, HOUSE_W, SLAB_THK, SLAB_THK+HOUSE_H)
# West
walls += cuboid_faces(0, WALL_THK, 0, HOUSE_W, SLAB_THK, SLAB_THK+HOUSE_H)
# East
walls += cuboid_faces(HOUSE_L-WALL_THK, HOUSE_L, 0, HOUSE_W, SLAB_THK, SLAB_THK+HOUSE_H)

# Inner wall (partition)
inner_wall = cuboid_faces(HOUSE_L/2-WALL_THK/2, HOUSE_L/2+WALL_THK/2, WALL_THK, HOUSE_W-WALL_THK, SLAB_THK, SLAB_THK+HOUSE_H)

# Roof
roof = cuboid_faces(0, HOUSE_L, 0, HOUSE_W, SLAB_THK+HOUSE_H, SLAB_THK+HOUSE_H+ROOF_THK)

# Door (visualized as solid, could be used for boolean subtraction)
door = cuboid_faces(HOUSE_L/10, HOUSE_L/10 + DOOR_W, 0, WALL_THK, SLAB_THK, SLAB_THK+DOOR_H)

# Windows
windows = []
windows.append(cuboid_faces(HOUSE_L/4, HOUSE_L/4 + WINDOW_W, HOUSE_W-WALL_THK, HOUSE_W, SLAB_THK+HOUSE_H/3, SLAB_THK+HOUSE_H/3 + WINDOW_H))
windows.append(cuboid_faces(3*HOUSE_L/4, 3*HOUSE_L/4 + WINDOW_W, HOUSE_W-WALL_THK, HOUSE_W, SLAB_THK+HOUSE_H/3, SLAB_THK+HOUSE_H/3 + WINDOW_H))

# ----------------------------
# PLOTTING FUNCTION
# ----------------------------
def plot_house(ax):
    add_faces(ax, floor, "lightgray", 1.0)
    add_faces(ax, walls, "beige", 0.6)
    add_faces(ax, inner_wall, "wheat", 0.6)
    add_faces(ax, roof, "brown", 0.8)
    add_faces(ax, door, "red", 0.8)
    for w in windows:
        add_faces(ax, w, "skyblue", 0.6)

    # Guidance axes
    ax.quiver(0,0,0, 5,0,0, color="r", linewidth=2)
    ax.quiver(0,0,0, 0,5,0, color="g", linewidth=2)
    ax.quiver(0,0,0, 0,0,5, color="b", linewidth=2)
    ax.text(5,0,0,"X (East)", color="r")
    ax.text(0,5,0,"Y (North)", color="g")
    ax.text(0,0,5,"Z (Up)", color="b")

    # Compass (N-E)
    compass_origin = (-1.5,-1.5,0)
    ax.quiver(*compass_origin, 2,0,0, color="orange", linewidth=2)
    ax.quiver(*compass_origin, 0,2,0, color="green", linewidth=2)
    ax.text(compass_origin[0]+2.1, compass_origin[1],0,"E")
    ax.text(compass_origin[0], compass_origin[1]+2.1,0,"N")

# ----------------------------
# MULTIPLE PERSPECTIVE PLOTS
# ----------------------------
fig = plt.figure(figsize=(15,7))

# Isometric view
ax1 = fig.add_subplot(121, projection='3d')
plot_house(ax1)
ax1.set_title("Isometric View")
ax1.view_init(elev=30, azim=45)

# Front view
ax2 = fig.add_subplot(122, projection='3d')
plot_house(ax2)
ax2.set_title("Front View")
ax2.view_init(elev=10, azim=0)

# Scale & labels
for ax in [ax1, ax2]:
    ax.set_xlim(-2, HOUSE_L*CM + 2)
    ax.set_ylim(-2, HOUSE_W*CM + 2)
    ax.set_zlim(0, (SLAB_THK+HOUSE_H+ROOF_THK)*CM + 2)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    ax.set_box_aspect([HOUSE_L, HOUSE_W, HOUSE_H+SLAB_THK+ROOF_THK])

plt.tight_layout()
plt.show()

# ---------------
fig = plt.figure(figsize=(15,7))
# 3rd view
ax1 = fig.add_subplot(121, projection='3d')
plot_house(ax1)
ax1.set_title("View1")
ax1.view_init(elev=15, azim=0)
plt.show()
# ---------------
fig = plt.figure(figsize=(15,7))
# 3rd view
ax1 = fig.add_subplot(121, projection='3d')
plot_house(ax1)
ax1.set_title("View2")
ax1.view_init(elev=15, azim=90)
plt.show()
# ---------------
fig = plt.figure(figsize=(15,7))
# 3rd view
ax1 = fig.add_subplot(121, projection='3d')
plot_house(ax1)
ax1.set_title("View3")
ax1.view_init(elev=15, azim=180)
plt.show()
# ---------------
fig = plt.figure(figsize=(15,7))
# 3rd view
ax1 = fig.add_subplot(121, projection='3d')
plot_house(ax1)
ax1.set_title("View4")
ax1.view_init(elev=15, azim=360)
plt.show()
