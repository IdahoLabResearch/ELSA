# 151 - Germanium, High Purity
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=032.

from elsa import EMaterial

m151 = EMaterial(name="Germanium, High Purity", color=(182, 62, 156))
m151.set_density("g/cm3", 5.323000)
m151.add_nuclide("Ge70", 2.057000e-01)
m151.add_nuclide("Ge72", 2.745000e-01)
m151.add_nuclide("Ge73", 7.750000e-02)
m151.add_nuclide("Ge74", 3.650000e-01)
m151.add_nuclide("Ge76", 7.730000e-02)
