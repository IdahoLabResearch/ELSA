# 77 - Cesium Iodide - 1 wt% Sodium doped
#  Formula is CsI(Na) but the formula isn't used in the calculation due to the Na dopant
#  Material information from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=141.
#  Material information from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m77 = EMaterial(name="Cesium Iodide - 1 wt% Sodium doped", color=(163, 167, 174))
m77.set_density("g/cm3", 4.510000)
m77.add_nuclide("Cs133", 4.975131e-01)
m77.add_nuclide("I127", 4.975123e-01)
m77.add_nuclide("Na23", 4.974640e-03)
