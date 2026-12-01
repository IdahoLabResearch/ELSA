# 327 - Steel, Low Carbon (1008)
# Active Standard ASTM A29/A29M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought, TABLE 1 Grade Designations and Chemical Compositions of Carbon Steel Bars, see grade designation 1008
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=e3df7e90a7d6404f8b5366fd1e6f9941

from elsa import EMaterial

m327 = EMaterial(name="Steel, Low Carbon (1008)", color=(125, 125, 125))
m327.set_density("g/cm3", 7.872000)
m327.add_nuclide("C12", 4.579631e-03)
m327.add_nuclide("C13", 4.953204e-05)
m327.add_nuclide("Mn55", 5.060157e-03)
m327.add_nuclide("P31", 7.180145e-04)
m327.add_nuclide("S32", 8.234741e-04)
m327.add_nuclide("S33", 6.501796e-06)
m327.add_nuclide("S34", 3.684351e-05)
m327.add_nuclide("S36", 8.669061e-08)
m327.add_nuclide("Fe54", 5.779102e-02)
m327.add_nuclide("Fe56", 9.071954e-01)
m327.add_nuclide("Fe57", 2.095110e-02)
m327.add_nuclide("Fe58", 2.788207e-03)
