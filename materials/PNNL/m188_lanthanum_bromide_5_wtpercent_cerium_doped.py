# 188 - Lanthanum Bromide - 5 wt% Cerium doped
#  Formula is LaBr3(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Density and formula from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m188 = EMaterial(name="Lanthanum Bromide - 5 wt% Cerium doped", color=(189, 62, 110))
m188.set_density("g/cm3", 5.080000)
m188.add_nuclide("Br79", 3.794308e-01)
m188.add_nuclide("Br81", 3.691010e-01)
m188.add_nuclide("Ce136", 2.288006e-05)
m188.add_nuclide("Ce138", 3.104268e-05)
m188.add_nuclide("Ce140", 1.093914e-02)
m188.add_nuclide("Ce142", 1.374535e-03)
m188.add_nuclide("La138", 2.123452e-04)
m188.add_nuclide("La139", 2.388882e-01)
