# 196 - Lithium Hydride
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=186.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-72.
# Density = 0.70 g/cm3 for pressed power (Table 51.14, Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960).
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists density of 0.76-0.77, 0.78, and 0.8 g/cm3 from different sources.

from elsa import EMaterial

m196 = EMaterial(name="Lithium Hydride", color=(0, 128, 255))
m196.set_density("g/cm3", 0.820000)
m196.add_nuclide("H1", 4.999425e-01)
m196.add_nuclide("H2", 5.750000e-05)
m196.add_nuclide("Li6", 3.795000e-02)
m196.add_nuclide("Li7", 4.620500e-01)
