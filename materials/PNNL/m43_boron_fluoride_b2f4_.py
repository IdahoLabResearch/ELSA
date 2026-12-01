# 43 - Boron Fluoride (B2F4)
# The 0.004058 g/cm3 density is calculated for 20C and 1.0 atmosphere using the ideal gas law.
# Density = 0.00399 g/cm3 at http://www.matweb.com/search/DataSheet.aspx?MatGUID=1505ad001ba3450db792e036eba3cc5d is evidently for 25C and 1.0 atmosphere.

from elsa import EMaterial

m43 = EMaterial(name="Boron Fluoride (B2F4)", color=(237, 2, 237))
m43.set_density("g/cm3", 0.004058)
m43.add_nuclide("B10", 6.633333e-02)
m43.add_nuclide("B11", 2.670000e-01)
m43.add_nuclide("F19", 6.666667e-01)
