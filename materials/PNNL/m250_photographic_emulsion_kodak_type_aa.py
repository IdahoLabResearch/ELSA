# 250 - Photographic Emulsion, Kodak Type AA
# physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html

from elsa import EMaterial

m250 = EMaterial(name="Photographic Emulsion, Kodak Type AA", color=(244, 208, 196))
m250.set_density("g/cm3", 2.200000)
m250.add_nuclide("H1", 4.402333e-01)
m250.add_nuclide("H2", 5.063265e-05)
m250.add_nuclide("C12", 2.525286e-01)
m250.add_nuclide("C13", 2.731281e-03)
m250.add_nuclide("N14", 7.462660e-02)
m250.add_nuclide("N15", 2.726332e-04)
m250.add_nuclide("O16", 1.480617e-01)
m250.add_nuclide("O17", 5.640048e-05)
m250.add_nuclide("O18", 3.042658e-04)
m250.add_nuclide("Br79", 2.056609e-02)
m250.add_nuclide("Br81", 2.000619e-02)
m250.add_nuclide("Ag107", 2.102710e-02)
m250.add_nuclide("Ag109", 1.953522e-02)
