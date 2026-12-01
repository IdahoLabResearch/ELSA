# 283 - Polyvinyl Toluene (PVT)
# Polyvinyl Toluene, or polyvinyltoluene, is abbreviated PVT (en.wikipedia.org/wiki/Polyvinyl_toluene).
# For polyvinyl toluene (PVT), density = 1.032 g/cm3 from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html for Plastic Scintillator, Vinyltoluene.

from elsa import EMaterial

m283 = EMaterial(name="Polyvinyl Toluene (PVT)", color=(251, 107, 117))
m283.set_density("g/cm3", 1.032000)
m283.add_nuclide("H1", 5.262553e-01)
m283.add_nuclide("H2", 6.052632e-05)
m283.add_nuclide("C12", 4.686158e-01)
m283.add_nuclide("C13", 5.068421e-03)
