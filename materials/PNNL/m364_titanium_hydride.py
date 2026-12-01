# 364 - Titanium Hydride
# Density from http://www.matweb.com/search/DataSheet.aspx?MatGUID=2f54b82a7d6d4a6db688180ac43b70d8

from elsa import EMaterial

m364 = EMaterial(name="Titanium Hydride", color=(90, 0, 180))
m364.set_density("g/cm3", 3.750000)
m364.add_nuclide("H1", 6.665900e-01)
m364.add_nuclide("H2", 7.666667e-05)
m364.add_nuclide("Ti46", 2.750000e-02)
m364.add_nuclide("Ti47", 2.480000e-02)
m364.add_nuclide("Ti48", 2.457333e-01)
m364.add_nuclide("Ti49", 1.803333e-02)
m364.add_nuclide("Ti50", 1.726667e-02)
