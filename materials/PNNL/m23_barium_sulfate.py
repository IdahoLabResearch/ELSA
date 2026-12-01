# 23 - Barium sulfate
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=114
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-51.

from elsa import EMaterial

m23 = EMaterial(name="Barium sulfate", color=(74, 97, 68))
m23.set_density("g/cm3", 4.500000)
m23.add_nuclide("O16", 6.650467e-01)
m23.add_nuclide("O17", 2.533333e-04)
m23.add_nuclide("O18", 1.366667e-03)
m23.add_nuclide("S32", 1.583167e-01)
m23.add_nuclide("S33", 1.250000e-03)
m23.add_nuclide("S34", 7.083333e-03)
m23.add_nuclide("S36", 1.666667e-05)
m23.add_nuclide("Ba130", 1.766667e-04)
m23.add_nuclide("Ba132", 1.683333e-04)
m23.add_nuclide("Ba134", 4.028333e-03)
m23.add_nuclide("Ba135", 1.098667e-02)
m23.add_nuclide("Ba136", 1.309000e-02)
m23.add_nuclide("Ba137", 1.872000e-02)
m23.add_nuclide("Ba138", 1.194967e-01)
