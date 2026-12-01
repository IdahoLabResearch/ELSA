# 289 - Propane (liquid)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=239.
# Formula from Sittig's Handbook of Toxic and Hazardous Chemicals and Carcinogens, 4th Edition, 2002.

from elsa import EMaterial

m289 = EMaterial(name="Propane (liquid)", color=(253, 113, 51))
m289.set_density("g/cm3", 0.430000)
m289.add_nuclide("H1", 7.271891e-01)
m289.add_nuclide("H2", 8.363636e-05)
m289.add_nuclide("C12", 2.698091e-01)
m289.add_nuclide("C13", 2.918182e-03)
