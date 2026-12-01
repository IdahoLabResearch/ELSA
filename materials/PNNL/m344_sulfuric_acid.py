# 344 - Sulfuric acid
#  Formula from https://webbook.nist.gov/cgi/cbook.cgi?ID=7664-93-9.  Density of 1.840 g/ml at 25 deg C is given for a 99.99% pure H2SO4 solution at
# https://www.sigmaaldrich.com/catalog/product/sial/435589?lang=en&region=US and https://www.chemicalbook.com/ChemicalProductProperty_EN_CB9675634.htm.
# A dentisy of 1.83g/cc is given for 20 deg C at https://www.engineeringtoolbox.com/indsulfuric-acid-density-d_2163.html.

from elsa import EMaterial

m344 = EMaterial(name="Sulfuric acid", color=(81, 199, 9))
m344.set_density("g/cm3", 1.840000)
m344.add_nuclide("H1", 2.856814e-01)
m344.add_nuclide("H2", 3.285714e-05)
m344.add_nuclide("S32", 1.357000e-01)
m344.add_nuclide("S33", 1.071429e-03)
m344.add_nuclide("S34", 6.071429e-03)
m344.add_nuclide("S36", 1.428571e-05)
m344.add_nuclide("O16", 5.700400e-01)
m344.add_nuclide("O17", 2.171429e-04)
m344.add_nuclide("O18", 1.171429e-03)
