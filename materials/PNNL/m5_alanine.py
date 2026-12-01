# 5 - Alanine
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=105.
# Density of 1.432 g/cm3 at 22 C is also given from PubChem.ncbi.nlm.nih.gov

from elsa import EMaterial

m5 = EMaterial(name="Alanine", color=(237, 92, 164))
m5.set_density("g/cm3", 1.420000)
m5.add_nuclide("H1", 5.383786e-01)
m5.add_nuclide("H2", 6.192067e-05)
m5.add_nuclide("C12", 2.283145e-01)
m5.add_nuclide("C13", 2.469388e-03)
m5.add_nuclide("N14", 7.664455e-02)
m5.add_nuclide("N15", 2.800054e-04)
m5.add_nuclide("O16", 1.534771e-01)
m5.add_nuclide("O17", 5.846337e-05)
m5.add_nuclide("O18", 3.153945e-04)
