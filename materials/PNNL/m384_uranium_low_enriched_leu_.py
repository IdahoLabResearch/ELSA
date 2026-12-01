# 384 - Uranium, Low Enriched (LEU)
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.
# Weight fractions from 'A Nondestructive Method for Discriminating MOX Fuel from LEU Fuel for Safeguards Purposes' by C. Willman, et al, April 10, 2006, at http://www.sciencedirect.com/, at the direct link  https://www.sciencedirect.com/science/article/pii/S0306454906000727, ANNALS OF NUCLEAR ENERGY Volume: 33 Issue: 9  Pages: 766-773 DOI: 10.1016/j.anucene.2006.04.006 Published: JUN 2006

from elsa import EMaterial

m384 = EMaterial(name="Uranium, Low Enriched (LEU)", color=(244, 56, 56))
m384.set_density("g/cm3", 18.944386)
m384.add_nuclide("U234", 2.714688e-04)
m384.add_nuclide("U235", 3.037195e-02)
m384.add_nuclide("U236", 1.391181e-04)
m384.add_nuclide("U238", 9.692175e-01)
