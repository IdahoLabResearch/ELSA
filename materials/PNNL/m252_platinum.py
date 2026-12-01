# 252 - Platinum
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=078.

from elsa import EMaterial

m252 = EMaterial(name="Platinum", color=(94, 109, 53))
m252.set_density("g/cm3", 21.450000)
m252.add_nuclide("Pt190", 1.200000e-04)
m252.add_nuclide("Pt192", 7.820000e-03)
m252.add_nuclide("Pt194", 3.286000e-01)
m252.add_nuclide("Pt195", 3.378000e-01)
m252.add_nuclide("Pt196", 2.521000e-01)
m252.add_nuclide("Pt198", 7.356000e-02)
