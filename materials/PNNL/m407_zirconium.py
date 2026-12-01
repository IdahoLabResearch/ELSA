# 407 - Zirconium
# Density from NIH PubChempubchem.ncbi.nlm.nih.gov

from elsa import EMaterial

m407 = EMaterial(name="Zirconium", color=(214, 214, 214))
m407.set_density("g/cm3", 6.520000)
m407.add_nuclide("Zr90", 5.145000e-01)
m407.add_nuclide("Zr91", 1.122000e-01)
m407.add_nuclide("Zr92", 1.715000e-01)
m407.add_nuclide("Zr94", 1.738000e-01)
m407.add_nuclide("Zr96", 2.800000e-02)
