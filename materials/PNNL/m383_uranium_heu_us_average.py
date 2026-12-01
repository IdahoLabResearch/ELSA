# 383 - Uranium, HEU, US Average
# Personal communication with Andy Luksic based on Y-12 information.
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m383 = EMaterial(name="Uranium, HEU, US Average", color=(246, 61, 61))
m383.set_density("g/cm3", 18.724760)
m383.add_nuclide("U234", 9.848508e-03)
m383.add_nuclide("U235", 9.321662e-01)
m383.add_nuclide("U236", 4.483869e-03)
m383.add_nuclide("U238", 5.350139e-02)
