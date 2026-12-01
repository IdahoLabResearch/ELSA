# 244 - P-terphenyl
# Formula and density from CRC 100th edition
# NIH PubChem lists densities of 1.23 and 1.234 g/cm3

from elsa import EMaterial

m244 = EMaterial(name="P-terphenyl", color=(227, 44, 116))
m244.set_density("g/cm3", 1.280000)
m244.add_nuclide("H1", 4.374497e-01)
m244.add_nuclide("H2", 5.031250e-05)
m244.add_nuclide("C12", 5.564812e-01)
m244.add_nuclide("C13", 6.018750e-03)
