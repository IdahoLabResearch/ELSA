# 225 - NE-213 Equivalent
#  Density and formula from http://dx.doi.org/10.1016/j.apradiso.2015.06.008 and also density from https://www.southernscientific.co.uk/data/file/9/5/Table%20of%20Physical%20Constants%20of%20Scintillators.1438855290.pdf

from elsa import EMaterial

m225 = EMaterial(name="NE-213 Equivalent", color=(196, 89, 233))
m225.set_density("g/cm3", 0.874000)
m225.add_nuclide("C12", 4.396889e-01)
m225.add_nuclide("C13", 4.755556e-03)
m225.add_nuclide("H1", 5.554917e-01)
m225.add_nuclide("H2", 6.388889e-05)
