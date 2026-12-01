# 353 - Tissue Equivalent-Gas, propane based  (TEG: PB)
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=264.

from elsa import EMaterial

m353 = EMaterial(
    name="Tissue Equivalent-Gas, propane based  (TEG: PB)", color=(255, 160, 160)
)
m353.set_density("g/cm3", 0.001826)
m353.add_nuclide("H1", 5.988735e-01)
m353.add_nuclide("H2", 6.887837e-05)
m353.add_nuclide("C12", 2.755577e-01)
m353.add_nuclide("C13", 2.980357e-03)
m353.add_nuclide("N14", 1.464871e-02)
m353.add_nuclide("N15", 5.351610e-05)
m353.add_nuclide("O16", 1.075554e-01)
m353.add_nuclide("O17", 4.097061e-05)
m353.add_nuclide("O18", 2.210257e-04)
