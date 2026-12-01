# 381 - Uranium, HEU, Health Physics Society
# Bioassay Programs for Uranium, HPS 13.22-1995, American National Standards Institute, Inc., Oct. 1995.
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m381 = EMaterial(name="Uranium, HEU, Health Physics Society", color=(252, 73, 73))
m381.set_density("g/cm3", 18.724868)
m381.add_nuclide("U234", 1.058218e-02)
m381.add_nuclide("U235", 9.323617e-01)
m381.add_nuclide("U236", 2.052627e-03)
m381.add_nuclide("U238", 5.500350e-02)
