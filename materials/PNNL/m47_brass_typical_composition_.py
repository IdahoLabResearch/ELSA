# 47 - Brass (typical composition)
# Average density, Weight fractions are adjusted so that they sum to unity, based on average values from:
# http://www.matweb.com/search/DataSheet.aspx?MatGUID=d3bd4617903543ada92f4c101c2a20e5 several trace elements not included
# Hundreds of types of brass are listed at this site.  Caution: best to input your specific weight fractions.

from elsa import EMaterial

m47 = EMaterial(name="Brass (typical composition)", color=(94, 204, 133))
m47.set_density("g/cm3", 8.070000)
m47.add_nuclide("Fe54", 5.799818e-05)
m47.add_nuclide("Fe56", 9.104473e-04)
m47.add_nuclide("Fe57", 2.102620e-05)
m47.add_nuclide("Fe58", 2.798201e-06)
m47.add_nuclide("Cu63", 4.622413e-01)
m47.add_nuclide("Cu65", 2.062205e-01)
m47.add_nuclide("Zn64", 1.563736e-01)
m47.add_nuclide("Zn66", 8.818873e-02)
m47.add_nuclide("Zn67", 1.284827e-02)
m47.add_nuclide("Zn68", 5.867588e-02)
m47.add_nuclide("Zn70", 1.939961e-03)
m47.add_nuclide("Sn112", 1.393848e-05)
m47.add_nuclide("Sn114", 9.483911e-06)
m47.add_nuclide("Sn115", 4.885651e-06)
m47.add_nuclide("Sn116", 2.089334e-04)
m47.add_nuclide("Sn117", 1.103582e-04)
m47.add_nuclide("Sn118", 3.480308e-04)
m47.add_nuclide("Sn119", 1.234345e-04)
m47.add_nuclide("Sn120", 4.681603e-04)
m47.add_nuclide("Sn122", 6.653107e-05)
m47.add_nuclide("Sn124", 8.319977e-05)
m47.add_nuclide("P31", 1.108257e-02)
