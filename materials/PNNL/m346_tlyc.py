# 346 - TLYC
#  Density and formula from http://dx.doi.org/10.1021/acs.cgd.7b00583

from elsa import EMaterial

m346 = EMaterial(name="TLYC", color=(57, 158, 152))
m346.set_density("g/cm3", 4.580000)
m346.add_nuclide("Tl203", 5.904000e-02)
m346.add_nuclide("Tl205", 1.409600e-01)
m346.add_nuclide("Li6", 7.590000e-03)
m346.add_nuclide("Li7", 9.241000e-02)
m346.add_nuclide("Y89", 1.000000e-01)
m346.add_nuclide("Cl35", 4.545600e-01)
m346.add_nuclide("Cl37", 1.454400e-01)
