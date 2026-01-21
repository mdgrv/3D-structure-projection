# Interactive 3D House Projection

# 1) IMPORT
import pyvista as pv

# 2) HELPER FUNCTION
def box(x0, x1, y0, y1, z0, z1):
    """Return a PyVista box for interactive plotting"""
    return pv.Box(bounds=(x0, x1, y0, y1, z0, z1))

# 3) INTERACTIVE PLOT USING PYVISTA

## 3.1) PyVista house elements
floor_pv = box(0,900,0,400,0,20) #add in cm: x0, x1, y0, y1, z0, z1
outer_walls = pv.MultiBlock()
outer_walls.append(box(0,900,0,20,20,370))
outer_walls.append(box(0,900,380,400,20,370))
outer_walls.append(box(0,20,0,400,20,370))
outer_walls.append(box(880,900,0,400,20,370))
inner_wall_pv = box(450,470,20,380,20,370)
door_pv = box(100,200,0,20,20,230)
windows_pv = pv.MultiBlock()
windows_pv.append(box(250,350,380,400,120,240))
windows_pv.append(box(550,650,380,400,120,240))
roof_pv = box(0,900,0,400,370,390)

## 3.2) PyVista interactive plot
plotter = pv.Plotter(window_size=(1300,850))
plotter.add_mesh(floor_pv,color="lightgray",opacity=1.0,show_edges=True)
plotter.add_mesh(outer_walls.combine(),color="tan",opacity=0.6,show_edges=True)
plotter.add_mesh(inner_wall_pv,color="wheat",opacity=0.6,show_edges=True)
plotter.add_mesh(roof_pv,color="brown",opacity=0.9,show_edges=True)
plotter.add_mesh(door_pv,color="red",opacity=0.8,show_edges=True)
plotter.add_mesh(windows_pv.combine(),color="skyblue",opacity=0.6,show_edges=True)
plotter.add_axes(line_width=3)
plotter.show_grid()
plotter.camera_position = "iso"
plotter.camera.zoom(1.2)
plotter.add_text("Layered 3D House – PyVista Interactive", font_size=12)
plotter.show()
