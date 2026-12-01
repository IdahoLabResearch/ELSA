# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

from materials.PNNL.m332_steel_stainless_304l import m332 as steel
from materials.PNNL.m4_air_dry_near_sea_level_ import m4 as air

materials = elsa.EMaterials([steel, air])

# Godiva import
godiva_path = "/Users/fernpa/PROJECTS/ELSA/examples/godiva.xml"
godiva_universe, materials, _ = elsa.ModelManager.load_root(godiva_path, materials)
rgGodiva = -elsa.openmc.Sphere(r=8.7407)

# Regions
rgUpperRod = elsa.RegionGenerator.ZRod(r=1.27, z0=9., z1=25.)
rgLowerRod = elsa.RegionGenerator.ZStitchedRods(rs=[1.27,5.08], zs=[-25.,-10.07,-8.8])

# Submodel
regions = [rgGodiva, rgLowerRod, rgUpperRod]
fills = [godiva_universe, steel, steel]
submodel = elsa.PeasSubmodel(fills, regions, air)

rgWorld = elsa.RegionGenerator.WorldBox(-10.,+10.,-10.,+10.,-25.,+25.,boundary_type="vacuum")
geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

settings = elsa.SettingsManager.quick_settings()

colors = materials.get_colors()
plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.x_plot(colors, 0., (-10.,+10.), (-25.,+25.)))

# Model
eModel= elsa.EModel(geometry, None, settings, None, plots)
eModel.export_to_model_xml("./examples/godiva_in_setup.xml")
