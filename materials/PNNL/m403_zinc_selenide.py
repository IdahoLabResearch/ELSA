# 403 - Zinc Selenide
# Formula and density from American Elements: www.americanelements.com

from elsa import EMaterial

m403 = EMaterial(name="Zinc Selenide", color=(244, 8, 141))
m403.set_density("g/cm3", 5.270000)
m403.add_nuclide("Zn64", 2.458500e-01)
m403.add_nuclide("Zn66", 1.386500e-01)
m403.add_nuclide("Zn67", 2.020000e-02)
m403.add_nuclide("Zn68", 9.225000e-02)
m403.add_nuclide("Zn70", 3.050000e-03)
m403.add_nuclide("Se74", 4.450000e-03)
m403.add_nuclide("Se76", 4.685000e-02)
m403.add_nuclide("Se77", 3.815000e-02)
m403.add_nuclide("Se78", 1.188500e-01)
m403.add_nuclide("Se80", 2.480500e-01)
m403.add_nuclide("Se82", 4.365000e-02)
