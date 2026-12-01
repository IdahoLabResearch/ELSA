# 78 - Cesium Iodide - 1 wt% Thalium doped
#  Formula is CsI(Tl) but the formula isn't used in the calculation due to the Tl dopant
#  Material information from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=141.
#  Material information from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m78 = EMaterial(name="Cesium Iodide - 1 wt% Thalium doped", color=(247, 45, 199))
m78.set_density("g/cm3", 4.510000)
m78.add_nuclide("Cs133", 4.975124e-01)
m78.add_nuclide("I127", 4.975127e-01)
m78.add_nuclide("Tl203", 1.468609e-03)
m78.add_nuclide("Tl205", 3.506353e-03)
