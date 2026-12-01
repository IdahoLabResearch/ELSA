# 320 - Sodium Iodide - 0.2 wt% Thalium Doped
#  Formula is NaI(Tl) but the formula isn't used in the calculation due to the Tl dopant
#  Densities from physics.nist.gov/cgi-bin/Star/compos.pl?matno=252.
#  Also page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, 2000.
#  MatWeb.com and NIH PubChem list density of 3.67 g/cm3.
#  AmericanElements.com lists density of 3.70 g/cm3 for sodium iodide and 3.67 g/cm3 for ultra-dry sodium iodide.
#  Material information from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/lanthanum-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain Safety Data Sheets and literature at St Gobain resource library @ https://www.crystals.saint-gobain.com/document-center

from elsa import EMaterial

m320 = EMaterial(name="Sodium Iodide - 0.2 wt% Thalium Doped", color=(241, 166, 0))
m320.set_density("g/cm3", 3.667000)
m320.add_nuclide("Na23", 4.995003e-01)
m320.add_nuclide("I127", 4.995006e-01)
m320.add_nuclide("Tl203", 2.949465e-04)
m320.add_nuclide("Tl205", 7.041947e-04)
