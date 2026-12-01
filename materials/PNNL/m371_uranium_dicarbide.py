# 371 - Uranium Dicarbide
# Density from https://physics.nist.gov/cgi-bin/Star/compos.pl?matno=270
# Formula from https://ibilabs.com/uranium-uranyl-thorium-compounds/uranium-compounds/uranium-dicarbide/

from elsa import EMaterial

m371 = EMaterial(name="Uranium Dicarbide", color=(217, 2, 2))
m371.set_density("g/cm3", 11.280000)
m371.add_nuclide("C12", 6.595333e-01)
m371.add_nuclide("C13", 7.133333e-03)
m371.add_nuclide("U234", 9.048959e-05)
m371.add_nuclide("U235", 1.012398e-02)
m371.add_nuclide("U236", 4.637271e-05)
m371.add_nuclide("U238", 3.230725e-01)
