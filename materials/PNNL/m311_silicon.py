# 311 - Silicon
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=014.

from elsa import EMaterial

m311 = EMaterial(name="Silicon", color=(217, 112, 42))
m311.set_density("g/cm3", 2.330000)
m311.add_nuclide("Si28", 9.222300e-01)
m311.add_nuclide("Si29", 4.685000e-02)
m311.add_nuclide("Si30", 3.092000e-02)
