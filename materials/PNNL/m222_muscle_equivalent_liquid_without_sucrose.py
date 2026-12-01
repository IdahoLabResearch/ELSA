# 222 - Muscle Equivalent-Liquid, without sucrose
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=204.

from elsa import EMaterial

m222 = EMaterial(
    name="Muscle Equivalent-Liquid, without sucrose", color=(255, 128, 128)
)
m222.set_density("g/cm3", 1.070000)
m222.add_nuclide("H1", 6.318020e-01)
m222.add_nuclide("H2", 7.266558e-05)
m222.add_nuclide("C12", 6.176848e-02)
m222.add_nuclide("C13", 6.680711e-04)
m222.add_nuclide("N14", 1.575131e-02)
m222.add_nuclide("N15", 5.754423e-05)
m222.add_nuclide("O16", 2.891755e-01)
m222.add_nuclide("O17", 1.101544e-04)
m222.add_nuclide("O18", 5.942539e-04)
