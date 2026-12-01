# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

fuel = elsa.EMaterial(name="fuel", color=(255,0,0))
fuel.set_density("sum")
fuel.add_nuclide("U235", 0.0449942)
fuel.add_nuclide("U238", 0.0024984)
fuel.add_nuclide("U234", 0.0004918)

rgWorld = elsa.RegionGenerator.WorldSphere(r=8.7407, boundary_type="vacuum")
submodel = elsa.HomogeneousSubmodel(fuel)
geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

settings = elsa.SettingsManager.quick_settings()

eModel= elsa.EModel(geometry, None, settings)
eModel.export_to_model_xml("./examples/godiva.xml")
