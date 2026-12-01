# 191 - Lead Tungstate (PWO)
# MatWeb Material Property Data www.matweb.com lists density of 8.28 g/cm3
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 8.24 g/cu cm (stolizite); 8.46 g/cu cm (raspite) from other sources.

from elsa import EMaterial

m191 = EMaterial(name="Lead Tungstate (PWO)", color=(3, 204, 3))
m191.set_density("g/cm3", 8.240000)
m191.add_nuclide("O16", 6.650467e-01)
m191.add_nuclide("O17", 2.533333e-04)
m191.add_nuclide("O18", 1.366667e-03)
m191.add_nuclide("W180", 2.000000e-04)
m191.add_nuclide("W182", 4.416667e-02)
m191.add_nuclide("W183", 2.385000e-02)
m191.add_nuclide("W184", 5.106667e-02)
m191.add_nuclide("W186", 4.738333e-02)
m191.add_nuclide("Pb204", 2.333333e-03)
m191.add_nuclide("Pb206", 4.016667e-02)
m191.add_nuclide("Pb207", 3.683333e-02)
m191.add_nuclide("Pb208", 8.733333e-02)
