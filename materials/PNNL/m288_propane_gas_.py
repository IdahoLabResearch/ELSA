# 288 - Propane (gas)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=238.
# Formula from Sittig's Handbook of Toxic and Hazardous Chemicals and Carcinogens, 4th Edition, 2002.

from elsa import EMaterial

m288 = EMaterial(name="Propane (gas)", color=(53, 60, 20))
m288.set_density("g/cm3", 0.001879)
m288.add_nuclide("H1", 7.271891e-01)
m288.add_nuclide("H2", 8.363636e-05)
m288.add_nuclide("C12", 2.698091e-01)
m288.add_nuclide("C13", 2.918182e-03)
