# 185 - Lanthanum Bromide - 0.5 wt% Cerium doped
#  Formula is LaBr3(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Density and formula from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m185 = EMaterial(name="Lanthanum Bromide - 0.5 wt% Cerium doped", color=(111, 209, 86))
m185.set_density("g/cm3", 5.080000)
m185.add_nuclide("Br79", 3.832139e-01)
m185.add_nuclide("Br81", 3.727812e-01)
m185.add_nuclide("Ce136", 2.310913e-06)
m185.add_nuclide("Ce138", 3.135347e-06)
m185.add_nuclide("Ce140", 1.104866e-03)
m185.add_nuclide("Ce142", 1.388297e-04)
m185.add_nuclide("La138", 2.155913e-04)
m185.add_nuclide("La139", 2.425401e-01)
