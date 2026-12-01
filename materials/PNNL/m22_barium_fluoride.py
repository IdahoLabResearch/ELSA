# 22 - Barium Fluoride
# Density = 4.89 g/cm3 and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=113.
# Density = 4.89 g/cm3 and formula from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.

from elsa import EMaterial

m22 = EMaterial(name="Barium Fluoride", color=(87, 167, 129))
m22.set_density("g/cm3", 4.890000)
m22.add_nuclide("F19", 6.666667e-01)
m22.add_nuclide("Ba130", 3.533333e-04)
m22.add_nuclide("Ba132", 3.366667e-04)
m22.add_nuclide("Ba134", 8.056667e-03)
m22.add_nuclide("Ba135", 2.197333e-02)
m22.add_nuclide("Ba136", 2.618000e-02)
m22.add_nuclide("Ba137", 3.744000e-02)
m22.add_nuclide("Ba138", 2.389933e-01)
