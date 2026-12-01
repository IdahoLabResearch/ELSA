# 63 - Calcium Sulfate
# http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=132
# http://www.matweb.com/search/DataSheet.aspx?MatGUID=58448e223d9a4f45ae0ad1155771c210
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-56.

from elsa import EMaterial

m63 = EMaterial(name="Calcium Sulfate", color=(89, 198, 152))
m63.set_density("g/cm3", 2.960000)
m63.add_nuclide("O16", 6.650467e-01)
m63.add_nuclide("O17", 2.533333e-04)
m63.add_nuclide("O18", 1.366667e-03)
m63.add_nuclide("S32", 1.583167e-01)
m63.add_nuclide("S33", 1.250000e-03)
m63.add_nuclide("S34", 7.083333e-03)
m63.add_nuclide("S36", 1.666667e-05)
m63.add_nuclide("Ca40", 1.615683e-01)
m63.add_nuclide("Ca42", 1.078333e-03)
m63.add_nuclide("Ca43", 2.250000e-04)
m63.add_nuclide("Ca44", 3.476667e-03)
m63.add_nuclide("Ca46", 6.666667e-06)
m63.add_nuclide("Ca48", 3.116667e-04)
