# 404 - Zinc Sulfide
# Formula and densities from NIH PubChempubchem.ncbi.nlm.nih.gov

from elsa import EMaterial

m404 = EMaterial(name="Zinc Sulfide", color=(87, 130, 80))
m404.set_density("g/cm3", 4.090000)
m404.add_nuclide("S32", 4.749500e-01)
m404.add_nuclide("S33", 3.750000e-03)
m404.add_nuclide("S34", 2.125000e-02)
m404.add_nuclide("S36", 5.000000e-05)
m404.add_nuclide("Zn64", 2.458500e-01)
m404.add_nuclide("Zn66", 1.386500e-01)
m404.add_nuclide("Zn67", 2.020000e-02)
m404.add_nuclide("Zn68", 9.225000e-02)
m404.add_nuclide("Zn70", 3.050000e-03)
