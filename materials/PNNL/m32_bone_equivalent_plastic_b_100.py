# 32 - Bone Equivalent Plastic, B-100
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=111.

from elsa import EMaterial

m32 = EMaterial(name="Bone Equivalent Plastic, B-100", color=(23, 62, 193))
m32.set_density("g/cm3", 1.450000)
m32.add_nuclide("H1", 5.137394e-01)
m32.add_nuclide("H2", 5.908683e-05)
m32.add_nuclide("C12", 3.498539e-01)
m32.add_nuclide("C13", 3.783925e-03)
m32.add_nuclide("N14", 1.209784e-02)
m32.add_nuclide("N15", 4.419701e-05)
m32.add_nuclide("O16", 1.582470e-02)
m32.add_nuclide("O17", 6.028033e-06)
m32.add_nuclide("O18", 3.251965e-05)
m32.add_nuclide("F19", 6.970445e-02)
m32.add_nuclide("Ca40", 3.378771e-02)
m32.add_nuclide("Ca42", 2.255047e-04)
m32.add_nuclide("Ca43", 4.705275e-05)
m32.add_nuclide("Ca44", 7.270521e-04)
m32.add_nuclide("Ca46", 1.394156e-06)
m32.add_nuclide("Ca48", 6.517677e-05)
