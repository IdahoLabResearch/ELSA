# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

fill = elsa.EMaterial(color=(204,0,0))
fill.add_element('O', 1)
materials = elsa.EMaterials([fill])

void = elsa.EMaterial(color=(204,255,255))
void.add_element('O', 1e-12)
materials = elsa.EMaterials([fill, void])

# Clover Region definition
xCoord = [+0.0, +0.0, +0.8, +0.8, +2.1, +1.9, +1.1, +1.0, +1.0, +1.8, +0.9, +0.1]
yCoord = [+1.0, +1.1, +1.9, +2.1, +0.8, +0.8, +0.0, +0.0, +0.1, +0.9, +1.8, +1.0]
sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
sketch.add_curve(pt0=(0.9,1.8),pt1=(0.1,1.0),tangent_to=(0.1,1.0), tangent_direction=(1.0,0), operation="ADD")
sketch.add_curve(pt0=(1.8,0.9),pt1=(1.0,0.1),tangent_to=(1.0,0.1), tangent_direction=(0,1.0), operation="ADD")
sketch.add_curve(pt0=(0.8,2.1),pt1=(2.1,0.8),tangent_to=(0.8,2.1), tangent_direction=(0,1.0), operation="ADD")
sketch.add_curve(pt0=(0.8,1.9),pt1=(0.0,1.1),tangent_to=(0.0,1.1), tangent_direction=(1.0,0), operation="SUBSTRACT")
sketch.add_curve(pt0=(1.9,0.8),pt1=(1.1,0.0),tangent_to=(1.1,0.0), tangent_direction=(0,1.0), operation="SUBSTRACT")
sketch.add_curve(pt0=(0.9,1.8),pt1=(1.8,0.9),tangent_to=(0.9,1.8), tangent_direction=(0,1.0), operation="SUBSTRACT")
rgClover = elsa.ParametricTools.ZExtrudedRegion(sketch)
rgsClover = elsa.MultiTransformGenerator.AxisRotates(rgClover, [0.,90.,180.,270.])
rgClover = elsa.CombineRegionGenerator.Merge(rgsClover)


# Peas Submodel
submodel = elsa.PeasSubmodel([fill], [rgClover], void)
rgWorld = elsa.RegionGenerator.WorldBox(-4.,+4.,-4.,+4.,-4.,+4.)

geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

colors = materials.get_colors()

plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.z_plot(colors, 0., (-4.,+4.), (-4.,+4.), res=125))

eModel= elsa.EModel(geometry, None, None, None, plots)
eModel.export_to_model_xml("./examples/parametric/clover.xml")
