# 392 - Water, Liquid
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov
# Density = 1.00000 g/cm3 at http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=276.

from elsa import EMaterial

m392 = EMaterial(name="Water, Liquid", color=(40, 40, 255))
m392.set_density("g/cm3", 0.997000)
m392.add_nuclide("H1", 6.665900e-01)
m392.add_nuclide("H2", 7.666667e-05)
m392.add_nuclide("O16", 3.325233e-01)
m392.add_nuclide("O17", 1.266667e-04)
m392.add_nuclide("O18", 6.833333e-04)
