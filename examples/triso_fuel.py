# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

# Materials definition
uo2 = elsa.EMaterial(name="uo2", color=(255, 0, 0))
uo2.add_nuclide('U235', 6.50610e-03)
uo2.add_nuclide('U238', 1.67300e-02)
uo2.add_nuclide('O16', 4.64720e-02)

buffer = elsa.EMaterial(name="buffer", color=(200, 200, 200))
buffer.add_element('C', 5.51511e-02)

ipyc = elsa.EMaterial(name="ipyc", color=(60, 60, 60))
ipyc.add_element('C', 9.52610e-02)

sic = elsa.EMaterial(name="sic", color=(120, 120, 40))
sic.add_element('C', 4.77597e-02)
sic.add_nuclide('Si28', 4.77597e-02)

opyc = elsa.EMaterial(name="opyc", color=(60, 60, 60))
opyc.add_element('C', 8.67377e-02)

graphite = elsa.EMaterial(name="graphite", color=(0, 0, 0))
graphite.add_element('C', 8.67377e-02)
graphite.add_s_alpha_beta('c_Graphite')

materials = elsa.EMaterials([uo2, buffer, ipyc, sic, opyc, graphite])

# OnionSubmodel
fills = [uo2, buffer, ipyc, sic, opyc, graphite]
regions = elsa.MultiRegionGenerator.Spheres(r=[0.025,0.034,0.038,0.0415,0.0455])
submodel = elsa.OnionSubmodel(fills, regions, "TRISO particle")

# Geometry
rgWorld = elsa.RegionGenerator.WorldSphere(r=0.128815, boundary_type="reflective")
geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

settings = elsa.SettingsManager.quick_settings(1000,500,50)

colors = materials.get_colors()
plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.x_plot(colors, 0., (-0.06,+0.06), (-0.06,+0.06)))

# Model
eModel = elsa.EModel(geometry, materials, settings, None, plots)
eModel.export_to_model_xml("./examples/triso.xml")
