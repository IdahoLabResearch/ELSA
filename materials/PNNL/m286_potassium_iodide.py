# 286 - Potassium Iodide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=236.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-83.
# CRC 100th Edition lists a density of 3.13 g/cm3.

from elsa import EMaterial

m286 = EMaterial(name="Potassium Iodide", color=(112, 38, 46))
m286.set_density("g/cm3", 3.130000)
m286.add_nuclide("K39", 4.662905e-01)
m286.add_nuclide("K40", 5.850000e-05)
m286.add_nuclide("K41", 3.365100e-02)
m286.add_nuclide("I127", 5.000000e-01)
