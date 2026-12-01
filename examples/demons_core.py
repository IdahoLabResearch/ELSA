# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

# Example taken from: 
#     Mikolaj Oettingen,
#     Criticality analysis of the Louis Slotin accident,
#     Nuclear Engineering and Design,
#     Volume 338,
#     2018,
#     https://www.sciencedirect.com/science/article/pii/S0029549318304837#s0015

import elsa

# Demon's core model
air = elsa.EMaterial(name="air", color=(204,255,255))
air.set_density("kg/m3", 1.225)
air.add_element('N', 0.78)
air.add_element('O', 0.21)
air.add_element('Ar', 0.01)

plutonium = elsa.EMaterial(name="plutonium", color=(255,100,0))
plutonium.set_density("g/cm3", 15.7)
plutonium.add_nuclide('Pu239', 9.38E-01)
plutonium.add_nuclide('Pu240', 4.87E-02)
plutonium.add_nuclide('Pu241', 3.10E-03)
plutonium.add_nuclide('Ga69', 5.90E-03)
plutonium.add_nuclide('Ga71', 4.10E-03)

nickel = elsa.EMaterial(name="nickel", color=(204,204,204))
nickel.set_density("g/cm3", 8.9)
nickel.add_element('Ni', 1.)

beO = elsa.EMaterial(name="beryllium", color=(204,0,255))
beO.set_density("g/cm3", 1.83)
beO.add_element('Be', 0.98, "wo")
beO.add_element('O', 0.02, "wo")

steel316 = elsa.EMaterial(name="steel", color=(128,128,128))
steel316.set_density("g/cm3", 7.86)
steel316.add_element('C', 1.85E-03, "wo")
steel316.add_element('Cr', 1.82E-01, "wo")
steel316.add_element('Fe', 6.67E-01, "wo")
steel316.add_element('Ni', 1.14E-01, "wo")
steel316.add_element('Mo', 1.45E-02, "wo")
steel316.add_element('Mn', 1.01E-02, "wo")
steel316.add_element('Si', 9.91E-03, "wo")
steel316.add_element('P', 4.04E-04, "wo")
steel316.add_element('S', 2.60E-04, "wo")

materials = elsa.EMaterials([air, plutonium, nickel, beO, steel316])

# Parameters
angleReflector = elsa.EParameter("angle", 0.)
params = elsa.EParameters([angleReflector])

# Regions
rgFuel = -elsa.openmc.Sphere(r=4.5409)
rgCore = -elsa.openmc.Sphere(r=4.5539)

rgBottomRefl =  -elsa.openmc.Sphere(r=16.5) & \
                +elsa.openmc.Sphere(r=4.5539) & \
                -elsa.openmc.ZPlane(0.)

rgTopReflector0 = -elsa.openmc.Sphere(r=11.4) & \
                  +elsa.openmc.Sphere(r=4.5539) & \
                  +elsa.openmc.ZPlane(0.)
rgTopReflectorVoid = elsa.RegionGenerator.ZStitchedRods(rs=[3,4.5],zs=[0.,9.5539,11.4])
rgTopReflector = elsa.CombineRegionGenerator.Remove(rgTopReflector0, rgTopReflectorVoid)
rgTopReflector = elsa.TransformRegionGenerator.AxisRotate(
    region= rgTopReflector, 
    angle_in_deg=angleReflector.value, 
    axis_origin=(-11.4,0.,0.), 
    axis_vector=(0.,-1.,0.),
    )

rgSteel0 = elsa.RegionGenerator.ZRodHollow(r0=15.,r1=16.5,z0=-16.3739, z1=-6.8739)
rgSteel1 = elsa.RegionGenerator.ZRodHollow(r0=15.,r1=33.0,z0=-16.8739, z1=-16.3739)
rgSteel = elsa.CombineRegionGenerator.Merge([rgSteel0, rgSteel1])

# Submodels
coreSubmodel = elsa.OnionSubmodel([plutonium, nickel], [rgFuel])

fills = [coreSubmodel.universe, beO, beO, steel316]
regions = [rgCore, rgBottomRefl, rgTopReflector, rgSteel]
submodel = elsa.PeasSubmodel(fills, regions, air)

# Geometry
rgWorld = elsa.RegionGenerator.WorldBox(-35.,+35.,-35.,+35.,-20.,+15.,boundary_type="vacuum")
geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

settings = elsa.SettingsManager.quick_settings()

colors = materials.get_colors()
plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.y_plot(colors, 0., (-35.,+35.), (-20.,+15.)))

# Geometry
eModel= elsa.EModel(geometry, None, settings, None, plots, params)
eModel.export_to_model_xml("./examples/demons_core.xml")
