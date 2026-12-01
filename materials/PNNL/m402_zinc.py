# 402 - Zinc
# Density from NIH PubChempubchem.ncbi.nlm.nih.gov

from elsa import EMaterial

m402 = EMaterial(name="Zinc", color=(59, 113, 65))
m402.set_density("g/cm3", 7.133000)
m402.add_nuclide("Zn64", 4.917000e-01)
m402.add_nuclide("Zn66", 2.773000e-01)
m402.add_nuclide("Zn67", 4.040000e-02)
m402.add_nuclide("Zn68", 1.845000e-01)
m402.add_nuclide("Zn70", 6.100000e-03)
