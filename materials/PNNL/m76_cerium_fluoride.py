# 76 - Cerium Fluoride
# Density = 6.16 g/cm3 and formula from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.

from elsa import EMaterial

m76 = EMaterial(name="Cerium Fluoride", color=(224, 146, 155))
m76.set_density("g/cm3", 6.160000)
m76.add_nuclide("F19", 7.500000e-01)
m76.add_nuclide("Ce136", 4.625000e-04)
m76.add_nuclide("Ce138", 6.275000e-04)
m76.add_nuclide("Ce140", 2.211250e-01)
m76.add_nuclide("Ce142", 2.778500e-02)
