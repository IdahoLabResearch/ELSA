# 69 - Carbon, Graphite (reactor grade)
# Density = 1.7 from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=906. This density is appropriate for reactor grade graphite.
# The density and boron equivalence of impurities can vary significantly for different types of graphite, and the boron equivalence of non-burnable impurities should be distinguished from the boron equivalence of burnable impurities in burnup calculations. The user should use values appropriate for his purpose.

from elsa import EMaterial

m69 = EMaterial(name="Carbon, Graphite (reactor grade)", color=(45, 45, 45))
m69.set_density("g/cm3", 1.700000)
m69.add_nuclide("B10", 2.210301e-07)
m69.add_nuclide("B11", 8.896740e-07)
m69.add_nuclide("C12", 9.892989e-01)
m69.add_nuclide("C13", 1.069999e-02)
