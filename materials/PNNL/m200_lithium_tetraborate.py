# 200 - Lithium Tetraborate
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=189.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-72.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists this material as ‘dilithium tetraborate’ without a density.

from elsa import EMaterial

m200 = EMaterial(name="Lithium Tetraborate", color=(11, 132, 248))
m200.set_density("g/cm3", 2.440000)
m200.add_nuclide("Li6", 1.167692e-02)
m200.add_nuclide("Li7", 1.421692e-01)
m200.add_nuclide("B10", 6.123077e-02)
m200.add_nuclide("B11", 2.464615e-01)
m200.add_nuclide("O16", 5.371531e-01)
m200.add_nuclide("O17", 2.046154e-04)
m200.add_nuclide("O18", 1.103846e-03)
