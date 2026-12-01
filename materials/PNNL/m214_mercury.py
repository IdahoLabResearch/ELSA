# 214 - Mercury
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=080.

from elsa import EMaterial

m214 = EMaterial(name="Mercury", color=(62, 8, 235))
m214.set_density("g/cm3", 13.546000)
m214.add_nuclide("Hg196", 1.500000e-03)
m214.add_nuclide("Hg198", 9.970000e-02)
m214.add_nuclide("Hg199", 1.687000e-01)
m214.add_nuclide("Hg200", 2.310000e-01)
m214.add_nuclide("Hg201", 1.318000e-01)
m214.add_nuclide("Hg202", 2.986000e-01)
m214.add_nuclide("Hg204", 6.870000e-02)
