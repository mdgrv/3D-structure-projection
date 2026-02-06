# Interactive 3D House Projection

# 1) IMPORT
import pyvista as pv

# 2) HELPER FUNCTION
def box(x0, x1, y0, y1, z0, z1):
    """Return a PyVista box for interactive plotting"""
    return pv.Box(bounds=(x0, x1, y0, y1, z0, z1))

# 3) INTERACTIVE PLOT USING PYVISTA

## 3.1) PyVista house elements
'''Add in cm: x0, x1, y0, y1, z0, z1'''

### Floor
floor_pv = box(  0,980,  0,520,-30,  0) 

### Outer walls
outer_walls = pv.MultiBlock()
#outer_walls.append(box(  0,980,  0, 20,  0,240)) #1 x-as lang/voor Z
outer_walls.append(box(  0,370,  0, 20,  0,240)) #1a x-as lang/voor Z L
outer_walls.append(box(610,640,  0, 20,  0,240)) #1b x-as lang/voor Z M
outer_walls.append(box(960,980,  0, 20,  0,240)) #1b x-as lang/voor Z R

#outer_walls.append(box(  0,980,500,520,  0,240)) #2 x-as lang/achter N
outer_walls.append(box(  0, 50,500,520,  0,240)) #2a x-as lang/achter N
outer_walls.append(box(210,980,500,520,  0,240)) #2b x-as lang/achter N
outer_walls.append(box( 50,210,500,520,  0,140)) #2c x-as lang/achter N
outer_walls.append(box( 50,210,500,520,200,240)) #2d x-as lang/achter N

#outer_walls.append(box(  0, 20,  0,520,  0,240)) #3 y-as voor W
outer_walls.append(box(  0, 20,  0,320,  0,240)) #3a y-as voor W
outer_walls.append(box(  0, 20,470,520,  0,240)) #3b y-as voor W
outer_walls.append(box(  0, 20,320,470,  0, 75)) #3c y-as voor W
outer_walls.append(box(  0, 20,320,470,200,240)) #3d y-as voor W

#outer_walls.append(box(960,980,  0,520,  0,240)) #4 y-as na O
outer_walls.append(box(960,980,220,420,  0,240)) #4 y-as na O M

### Windows
windows_pv = pv.MultiBlock()
windows_pv.append(box(  7, 13,320,470, 75,200)) #W raam living voor
windows_pv.append(box( 50,210,507,513,140,200)) #N raam living hoog
windows_pv.append(box(640,800,  7, 13,  0,240)) #Z raam1 L
windows_pv.append(box(800,960,  7, 13,  0,240)) #Z raam2 R
windows_pv.append(box(966,973, 20,220,  0,240)) #O raam1 vast
windows_pv.append(box(966,973,420,500,  0,240)) #O raam2 kiep
windows_pv.append(box(370,610,212,218,140,240)) #Z raam buikeu

# Inner walls
inner_wall_pv = pv.MultiBlock()
inner_wall_pv.append(box(350,370, 20, 60,  0,240)) #stukje vr bui keu L
inner_wall_pv.append(box(610,630, 20, 60,  0,240)) #stukje vr bui keu R
inner_wall_pv.append(box(350,370,150,430,  0,240)) #binnen living
inner_wall_pv.append(box(610,630,150,430,  0,240)) #binnen slpk
inner_wall_pv.append(box(370,610,210,220,  0,140)) #buikeu halve wand
inner_wall_pv.append(box(630,870,210,220,  0,240)) #bikeu wand

### Doors
#door_pv = pv.MultiBlock()
#door_pv.append(box(100,200,0,20,  0,200))

### Roof
roof_pv = box(  0,980,  0,520,240,270)


## 3.2) PyVista interactive plot

### Add elements
plotter = pv.Plotter(window_size=(1300,950))
plotter.add_mesh(floor_pv,color="tan",opacity=1.0,show_edges=False)
plotter.add_mesh(outer_walls.combine(),color="white",opacity=1.0,show_edges=False)
plotter.add_mesh(windows_pv.combine(),color="skyblue",opacity=0.5,show_edges=False)
plotter.add_mesh(inner_wall_pv.combine(),color="white",opacity=1.0,show_edges=False)
#plotter.add_mesh(door_pv.combine(),color="skyblue",opacity=0.5,show_edges=False)
plotter.add_mesh(roof_pv,color="darkgray",opacity=1.0,show_edges=False)

### Settings plot
plotter.add_axes(line_width=3)
plotter.show_grid()
plotter.camera_position = "iso"
plotter.camera.zoom(1.2)
plotter.add_text("d-sels", font_size=5)
plotter.show()

