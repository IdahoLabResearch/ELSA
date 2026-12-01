# 352 - Tissue Equivalent-Gas, methane based  (TEG: MB)
# Density and weight fractions from https://physics.nist.gov/cgi-bin/Star/compos.pl?matno=263

from elsa import EMaterial

m352 = EMaterial(
    name="Tissue Equivalent-Gas, methane based  (TEG: MB)", color=(252, 177, 177)
)
m352.set_density("g/cm3", 0.001064)
m352.add_nuclide("H1", 6.051701e-01)
m352.add_nuclide("H2", 6.960257e-05)
m352.add_nuclide("C12", 2.250265e-01)
m352.add_nuclide("C13", 2.433826e-03)
m352.add_nuclide("N14", 1.498331e-02)
m352.add_nuclide("N15", 5.473851e-05)
m352.add_nuclide("O16", 1.518918e-01)
m352.add_nuclide("O17", 5.785950e-05)
m352.add_nuclide("O18", 3.121368e-04)
