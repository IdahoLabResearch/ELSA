# 92 - Concrete, Hanford Dry
# Table 1 of Concrete and Criticality by R. D. Carter, RHO-SA-30, June, 1978, Rockwell Hanford Operations.
# Based on Table 9.1.12-7 of Engineering Compendium on Radiation Shielding edited by R.G. Jaeger, et al, Vol.2, Shielding Materials, Springer-Verlag, 1975, total concrete shrinkage due to drying can be about 1 part in 1000, so the density would only increase to about 2.169 x 1.001^3 = 2.176 g/cm3.

from elsa import EMaterial

m92 = EMaterial(name="Concrete, Hanford Dry", color=(8, 76, 8))
m92.set_density("g/cm3", 2.180000)
m92.add_nuclide("H1", 7.842831e-02)
m92.add_nuclide("H2", 9.020293e-06)
m92.add_nuclide("O16", 5.941433e-01)
m92.add_nuclide("O17", 2.263244e-04)
m92.add_nuclide("O18", 1.220961e-03)
m92.add_nuclide("Na23", 1.863963e-03)
m92.add_nuclide("Mg24", 9.053456e-03)
m92.add_nuclide("Mg25", 1.146152e-03)
m92.add_nuclide("Mg26", 1.261914e-03)
m92.add_nuclide("Al27", 5.083045e-02)
m92.add_nuclide("Si28", 1.801429e-01)
m92.add_nuclide("Si29", 9.151397e-03)
m92.add_nuclide("Si30", 6.039727e-03)
m92.add_nuclide("K39", 6.133644e-03)
m92.add_nuclide("K40", 7.695164e-07)
m92.add_nuclide("K41", 4.426495e-04)
m92.add_nuclide("Ca40", 3.835707e-02)
m92.add_nuclide("Ca42", 2.560013e-04)
m92.add_nuclide("Ca43", 5.341604e-05)
m92.add_nuclide("Ca44", 8.253767e-04)
m92.add_nuclide("Ca46", 1.582697e-06)
m92.add_nuclide("Ca48", 7.399111e-05)
m92.add_nuclide("Fe54", 1.188738e-03)
m92.add_nuclide("Fe56", 1.866064e-02)
m92.add_nuclide("Fe57", 4.309555e-04)
m92.add_nuclide("Fe58", 5.735226e-05)
