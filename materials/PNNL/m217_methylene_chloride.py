# 217 - Methylene Chloride
# Formula and density from MatWeb www.matweb.com.  Densities of 1.318-1.329 g/cm3 are also listed.
# Formula and density also in CRC Handbook of Chemistry and Physics, 89th edition (www.hbcpnetbase.com), page 3-156.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 1.3, 1.322, 1.3255, and 1.33 g/cm3 from different sources.

from elsa import EMaterial

m217 = EMaterial(name="Methylene Chloride", color=(43, 112, 121))
m217.set_density("g/cm3", 1.326600)
m217.add_nuclide("H1", 3.999540e-01)
m217.add_nuclide("H2", 4.600000e-05)
m217.add_nuclide("C12", 1.978600e-01)
m217.add_nuclide("C13", 2.140000e-03)
m217.add_nuclide("Cl35", 3.030400e-01)
m217.add_nuclide("Cl37", 9.696000e-02)
