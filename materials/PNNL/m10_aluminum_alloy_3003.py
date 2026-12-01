# 10 - Aluminum, alloy 3003
# Density = 2.73 g/cm3 and weight fractions from http://www.matweb.com/search/DataSheet.aspx?MatGUID=fd4a40f87d3f4912925e5e6eab1fbc40.

from elsa import EMaterial

m10 = EMaterial(name="Aluminum, alloy 3003", color=(173, 173, 173))
m10.set_density("g/cm3", 2.730000)
m10.add_nuclide("Al27", 9.879236e-01)
m10.add_nuclide("Si28", 2.970728e-03)
m10.add_nuclide("Si29", 1.509153e-04)
m10.add_nuclide("Si30", 9.960088e-05)
m10.add_nuclide("Mn55", 6.198207e-03)
m10.add_nuclide("Fe54", 1.104845e-04)
m10.add_nuclide("Fe56", 1.734370e-03)
m10.add_nuclide("Fe57", 4.005416e-05)
m10.add_nuclide("Fe58", 5.330473e-06)
m10.add_nuclide("Cu63", 3.705469e-04)
m10.add_nuclide("Cu65", 1.653127e-04)
m10.add_nuclide("Zn64", 1.134996e-04)
m10.add_nuclide("Zn66", 6.400943e-05)
m10.add_nuclide("Zn67", 9.325572e-06)
m10.add_nuclide("Zn68", 4.258832e-05)
m10.add_nuclide("Zn70", 1.408069e-06)
