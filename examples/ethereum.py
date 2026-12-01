# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

ether = elsa.EMaterial(name="Ether", color=(40,40,40))
ether.set_density("g/cm3", 0.714)
ether.add_element('C', 4)
ether.add_element('H', 10)
ether.add_element('O', 1)
materials = elsa.EMaterials([ether])

# Upper Part of the Ethereum Volume
xCoord = [-1.5, +0.0, +1.5, +0.0, +0.0,  +0.0, ]
yCoord = [+0.0, +0.0, +0.0, +0.0, +0.86, -0.86,]
zCoord = [-0.5, +1.5, -0.5, -1.5, -0.24, -0.24,]
rgEtherUp = elsa.RegionGenerator.ConvexHull(xCoord, yCoord, zCoord)

# Lower Part of the Ethereum Volume
xCoord = [-1.5, +0.0, +1.5, +0.0, +0.0]
yCoord = [+0.0, -0.5, +0.0, +0.5, +0.0]
zCoord = [-1.0, -1.0, -1.0, -1.0, -3.0]
rgEtherDown = elsa.RegionGenerator.ConvexHull(xCoord, yCoord, zCoord)

# Region of the lower part of Ethereum Volume to remove
xCoord = [-1.5, +0.0, +1.5]
yCoord = [-1.0, -2.0, -1.0]
sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
rgEtherMinus = elsa.ParametricTools.YExtrudedRegion(sketch)

# Peas Submodel
submodel = elsa.PeasSubmodel([ether, ether], [rgEtherUp, rgEtherDown & ~rgEtherMinus], None)
rgWorld = elsa.RegionGenerator.WorldSphere(0.,0.,-1, 4.)

geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

colors = materials.get_colors()

plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.x_plot(colors, 0., (-4.,+4.), (-5.,+3.)))
plots.append(elsa.PlotManager.y_plot(colors, 0., (-4.,+4.), (-5.,+3.)))

eModel= elsa.EModel(geometry, None, None, None, plots)
eModel.export_to_model_xml("./examples/ethereum.xml")
