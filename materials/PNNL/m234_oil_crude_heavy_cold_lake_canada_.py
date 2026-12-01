# 234 - Oil, Crude (Heavy, Cold Lake, Canada)
# Weight fractions from Table 4.1 of Handbook of Petroleum Analysis by James G. Speight, 2001 by John Wiley and Sons, ISBN 0-471-36167-4 on Knovel Database.
# Density range for heavy oil is 0.92 to 1.02 g/cm3 (meeting.helcom.fi/c/document_library/get_file?folderId=74984...pdf).
# The composition of this oil is very similar to Mexican crude which has a density of 0.975 g/cm3: Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, 10th edition.

from elsa import EMaterial

m234 = EMaterial(name="Oil, Crude (Heavy, Cold Lake, Canada)", color=(47, 9, 173))
m234.set_density("g/cm3", 0.970000)
m234.add_nuclide("H1", 5.888067e-01)
m234.add_nuclide("H2", 6.772056e-05)
m234.add_nuclide("C12", 3.934847e-01)
m234.add_nuclide("C13", 4.255824e-03)
m234.add_nuclide("N14", 1.623958e-03)
m234.add_nuclide("N15", 5.932802e-06)
m234.add_nuclide("O16", 3.914457e-03)
m234.add_nuclide("O17", 1.491117e-06)
m234.add_nuclide("O18", 8.044183e-06)
m234.add_nuclide("S32", 7.438829e-03)
m234.add_nuclide("S33", 5.873378e-05)
m234.add_nuclide("S34", 3.328247e-04)
m234.add_nuclide("S36", 7.831170e-07)
