# 351 - Tissue Equivalent, MS20
# Density and weight fractions from https://physics.nist.gov/cgi-bin/Star/compos.pl?mode=text&matno=200

from elsa import EMaterial

m351 = EMaterial(name="Tissue Equivalent, MS20", color=(250, 173, 173))
m351.set_density("g/cm3", 1.000000)
m351.add_nuclide("H1", 5.462861e-01)
m351.add_nuclide("H2", 6.283012e-05)
m351.add_nuclide("C12", 3.259625e-01)
m351.add_nuclide("C13", 3.525521e-03)
m351.add_nuclide("N14", 8.587237e-03)
m351.add_nuclide("N15", 3.137173e-05)
m351.add_nuclide("O16", 7.882208e-02)
m351.add_nuclide("O17", 3.002535e-05)
m351.add_nuclide("O18", 1.619789e-04)
m351.add_nuclide("Mg24", 2.871939e-02)
m351.add_nuclide("Mg25", 3.635826e-03)
m351.add_nuclide("Mg26", 4.003045e-03)
m351.add_nuclide("Cl35", 1.304531e-04)
m351.add_nuclide("Cl37", 4.173949e-05)
