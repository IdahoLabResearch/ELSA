# 202 - Lutetium Aluminum Garnet (LuAG)
# The formula is listed as Al5Lu3O12 at en.wikipedia.org/wiki/LuAG
# Also at 'Preparation and characterization of nanoscale lutetium aluminum garnet (LuAG) powders doped by Eu3+' by Dominik Uhlicha, et al. Optical Materials 29, 1505-1509 (2007).
# Density from MatWeb Material Property Data www.matweb.com.

from elsa import EMaterial

m202 = EMaterial(name="Lutetium Aluminum Garnet (LuAG)", color=(172, 239, 178))
m202.set_density("g/cm3", 6.730000)
m202.add_nuclide("O16", 5.985420e-01)
m202.add_nuclide("O17", 2.280000e-04)
m202.add_nuclide("O18", 1.230000e-03)
m202.add_nuclide("Al27", 2.500000e-01)
m202.add_nuclide("Lu175", 1.461015e-01)
m202.add_nuclide("Lu176", 3.898500e-03)
