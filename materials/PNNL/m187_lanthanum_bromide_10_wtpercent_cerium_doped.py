# 187 - Lanthanum Bromide - 10 wt% Cerium doped
#  Formula is LaBr3(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Density and formula from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m187 = EMaterial(name="Lanthanum Bromide - 10 wt% Cerium doped", color=(2, 28, 100))
m187.set_density("g/cm3", 5.080000)
m187.add_nuclide("Br79", 3.795128e-01)
m187.add_nuclide("Br81", 3.691809e-01)
m187.add_nuclide("Ce136", 4.577021e-05)
m187.add_nuclide("Ce138", 6.209904e-05)
m187.add_nuclide("Ce140", 2.188311e-02)
m187.add_nuclide("Ce142", 2.749676e-03)
m187.add_nuclide("La138", 2.012129e-04)
m187.add_nuclide("La139", 2.263644e-01)
