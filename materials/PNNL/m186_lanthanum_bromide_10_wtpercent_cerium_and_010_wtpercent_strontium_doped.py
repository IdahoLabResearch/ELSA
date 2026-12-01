# 186 - Lanthanum Bromide - 10 wt% Cerium and 0.10 wt% Strontium doped
#  Formula is LaBr3(Ce, Sr) but the formula isn't used in the calculation due to the Ce, Sr dopant
#  Density and formula from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m186 = EMaterial(
    name="Lanthanum Bromide - 10 wt% Cerium and 0.10 wt% Strontium doped",
    color=(133, 184, 130),
)
m186.set_density("g/cm3", 5.080000)
m186.add_nuclide("Br79", 3.801754e-01)
m186.add_nuclide("Br81", 3.698254e-01)
m186.add_nuclide("Ce136", 4.624947e-05)
m186.add_nuclide("Ce138", 6.274928e-05)
m186.add_nuclide("Ce140", 2.211225e-02)
m186.add_nuclide("Ce142", 2.778468e-03)
m186.add_nuclide("La138", 1.996004e-04)
m186.add_nuclide("La139", 2.245504e-01)
m186.add_nuclide("Sr84", 1.397712e-06)
m186.add_nuclide("Sr86", 2.460972e-05)
m186.add_nuclide("Sr87", 1.747140e-05)
m186.add_nuclide("Sr88", 2.061126e-04)
