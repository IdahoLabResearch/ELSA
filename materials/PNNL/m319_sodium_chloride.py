# 319 - Sodium Chloride
# www.matweb.com/search/DataSheet.aspx?MatGUID=472cb23059a343df924c69c25a1779ee
# NIH PubChem lists densities of 2.165 and 2.17 g/cm3.
# AmericanElements.com lists 2.16 g/cm3.
# WebMineral.com and CRC 100th edition list 2.17 g/cm3 for NaCl halite.

from elsa import EMaterial

m319 = EMaterial(name="Sodium Chloride", color=(255, 180, 0))
m319.set_density("g/cm3", 2.170000)
m319.add_nuclide("Na23", 5.000000e-01)
m319.add_nuclide("Cl35", 3.788000e-01)
m319.add_nuclide("Cl37", 1.212000e-01)
