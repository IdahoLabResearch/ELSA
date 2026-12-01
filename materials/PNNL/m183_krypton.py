# 183 - Krypton
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=036.

from elsa import EMaterial

m183 = EMaterial(name="Krypton", color=(116, 231, 156))
m183.set_density("g/cm3", 0.003478)
m183.add_nuclide("Kr78", 3.550000e-03)
m183.add_nuclide("Kr80", 2.286000e-02)
m183.add_nuclide("Kr82", 1.159300e-01)
m183.add_nuclide("Kr83", 1.150000e-01)
m183.add_nuclide("Kr84", 5.698700e-01)
m183.add_nuclide("Kr86", 1.727900e-01)
