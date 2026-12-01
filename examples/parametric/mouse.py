# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

fill = elsa.EMaterial(color=(204,0,0))
fill.add_element('O', 1)
materials = elsa.EMaterials([fill])

void = elsa.EMaterial(color=(204,255,255))
void.add_element('O', 1e-12)
materials = elsa.EMaterials([fill, void])

# Mouse Region definition
rCoord = [+0.0, +1.7, +1.0, +0.0]
yCoord = [-2.0, +1.0, +1.7, +2.0]
sketch = elsa.Sketch(list(zip(rCoord, yCoord)))
sketch.add_curve(pt0=(+0.0,-2.0), pt1=(+1.7,+1.0), r=2., center_side="IN", operation="ADD")
sketch.add_curve(pt0=(+0.0,+2.0), pt1=(+1.0,+1.7), r=2., center_side="IN", operation="ADD")
sketch.add_curve(pt0=(+1.7,+1.0), pt1=(+1.0,+1.7), r=1.5, center_side="OUT", operation="ADD")
rgMouse = elsa.ParametricTools.ZRevolvedRegion(sketch)

# Peas Submodel
submodel = elsa.PeasSubmodel([fill], [rgMouse], void)
rgWorld = elsa.RegionGenerator.WorldBox(-4.,+4.,-4.,+4.,-4.,+4.)

geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

colors = materials.get_colors()

plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.x_plot(colors, 0., (-4.,+4.), (-4.,+4.), res=125))
plots.append(elsa.PlotManager.y_plot(colors, 0., (-4.,+4.), (-4.,+4.), res=125))

eModel= elsa.EModel(geometry, None, None, None, plots)
eModel.export_to_model_xml("./examples/parametric/mouse.xml")
