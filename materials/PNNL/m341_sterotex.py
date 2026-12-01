# 341 - Sterotex
# LA-10860-MS, Criticality Dimensions of Systems Containing 235U, 239Pu, and 233U by H. C. Paxton and N. L. Pruvost, 1986 revision issued July 1987, page 200.

from elsa import EMaterial

m341 = EMaterial(name="Sterotex", color=(136, 78, 87))
m341.set_density("g/cm3", 0.862000)
m341.add_nuclide("H1", 6.357650e-01)
m341.add_nuclide("H2", 7.312139e-05)
m341.add_nuclide("C12", 3.259543e-01)
m341.add_nuclide("C13", 3.525434e-03)
m341.add_nuclide("O16", 3.459780e-02)
m341.add_nuclide("O17", 1.317919e-05)
m341.add_nuclide("O18", 7.109827e-05)
