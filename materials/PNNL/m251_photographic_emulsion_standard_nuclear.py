# 251 - Photographic Emulsion, Standard Nuclear
# physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html

from elsa import EMaterial

m251 = EMaterial(name="Photographic Emulsion, Standard Nuclear", color=(101, 194, 229))
m251.set_density("g/cm3", 3.815000)
m251.add_nuclide("H1", 4.070263e-01)
m251.add_nuclide("H2", 4.681341e-05)
m251.add_nuclide("C12", 1.732090e-01)
m251.add_nuclide("C13", 1.873381e-03)
m251.add_nuclide("N14", 3.999317e-02)
m251.add_nuclide("N15", 1.461070e-04)
m251.add_nuclide("O16", 1.199363e-01)
m251.add_nuclide("O17", 4.568683e-05)
m251.add_nuclide("O18", 2.464684e-04)
m251.add_nuclide("S32", 1.629212e-03)
m251.add_nuclide("S33", 1.286356e-05)
m251.add_nuclide("S34", 7.289349e-05)
m251.add_nuclide("S36", 1.715141e-07)
m251.add_nuclide("Br79", 6.444833e-02)
m251.add_nuclide("Br81", 6.269377e-02)
m251.add_nuclide("Ag107", 6.630417e-02)
m251.add_nuclide("Ag109", 6.159986e-02)
m251.add_nuclide("I127", 7.154524e-04)
