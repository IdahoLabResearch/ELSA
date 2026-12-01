# 382 - Uranium, HEU, Russian Average
# Personal communication with Andy Luksic based on Y-12 information.
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m382 = EMaterial(name="Uranium, HEU, Russian Average", color=(221, 10, 10))
m382.set_density("g/cm3", 18.732854)
m382.add_nuclide("U234", 9.722065e-03)
m382.add_nuclide("U235", 8.989824e-01)
m382.add_nuclide("U236", 3.797983e-03)
m382.add_nuclide("U238", 8.749751e-02)
