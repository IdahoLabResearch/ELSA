# 287 - Potassium Oxide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=237.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-83.
# CRC 100th Edition lists a density of 2.35 g/cm3.

from elsa import EMaterial

m287 = EMaterial(name="Potassium Oxide", color=(82, 25, 178))
m287.set_density("g/cm3", 2.320000)
m287.add_nuclide("O16", 3.325233e-01)
m287.add_nuclide("O17", 1.266667e-04)
m287.add_nuclide("O18", 6.833333e-04)
m287.add_nuclide("K39", 6.217207e-01)
m287.add_nuclide("K40", 7.800000e-05)
m287.add_nuclide("K41", 4.486800e-02)
