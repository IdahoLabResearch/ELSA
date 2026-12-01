# 273 - Polyethylene Terephthalate (PET)
# Density from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html.
# Density = 1.40 g/cm3 physics.nist.gov/cgi-bin/Star/compos.pl?matno=222.

from elsa import EMaterial

m273 = EMaterial(name="Polyethylene Terephthalate (PET)", color=(13, 152, 135))
m273.set_density("g/cm3", 1.380000)
m273.add_nuclide("H1", 3.635945e-01)
m273.add_nuclide("H2", 4.181818e-05)
m273.add_nuclide("C12", 4.496818e-01)
m273.add_nuclide("C13", 4.863636e-03)
m273.add_nuclide("O16", 1.813764e-01)
m273.add_nuclide("O17", 6.909091e-05)
m273.add_nuclide("O18", 3.727273e-04)
