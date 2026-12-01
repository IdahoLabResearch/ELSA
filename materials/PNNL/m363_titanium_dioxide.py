# 363 - Titanium Dioxide
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=265.

from elsa import EMaterial

m363 = EMaterial(name="Titanium Dioxide", color=(90, 4, 180))
m363.set_density("g/cm3", 4.260000)
m363.add_nuclide("O16", 6.650467e-01)
m363.add_nuclide("O17", 2.533333e-04)
m363.add_nuclide("O18", 1.366667e-03)
m363.add_nuclide("Ti46", 2.750000e-02)
m363.add_nuclide("Ti47", 2.480000e-02)
m363.add_nuclide("Ti48", 2.457333e-01)
m363.add_nuclide("Ti49", 1.803333e-02)
m363.add_nuclide("Ti50", 1.726667e-02)
