# 321 - Sodium Iodide with 0.8 wt% Lithium - 0.10 wt% Thalium doped
#  Formula is NaIL(Tl) but the formula isn't used in the calculation due to the Tl dopant
#  Material information from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m321 = EMaterial(
    name="Sodium Iodide with 0.8 wt% Lithium - 0.10 wt% Thalium doped",
    color=(248, 180, 7),
)
m321.set_density("g/cm3", 3.660000)
m321.add_nuclide("I127", 4.742110e-01)
m321.add_nuclide("Na23", 4.386780e-01)
m321.add_nuclide("Li6", 2.845250e-02)
m321.add_nuclide("Li7", 5.821950e-02)
m321.add_nuclide("Tl203", 1.295928e-04)
m321.add_nuclide("Tl205", 3.094072e-04)
