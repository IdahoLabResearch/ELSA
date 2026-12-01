# 75 - Cerium Bromide
#  CeBr3 is Enhanced Lanthanum Bromide
#  Density and formula from https://www.berkeleynucleonics.com/sites/default/files/products/datasheets/cebr3_datasheet_2017.pdf.  Advatech at https://www.advatech-uk.co.uk/cebr3.html gives a density of 5.1.

from elsa import EMaterial

m75 = EMaterial(name="Cerium Bromide", color=(108, 110, 113))
m75.set_density("g/cm3", 5.200000)
m75.add_nuclide("Ce136", 4.625000e-04)
m75.add_nuclide("Ce138", 6.275000e-04)
m75.add_nuclide("Ce140", 2.211250e-01)
m75.add_nuclide("Ce142", 2.778500e-02)
m75.add_nuclide("Br79", 3.801750e-01)
m75.add_nuclide("Br81", 3.698250e-01)
