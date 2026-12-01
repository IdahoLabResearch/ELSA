# 239 - Oil, Hydraulic
# Density = 0.871 g/cm3 from MatWeb www.matweb.com ‘Phillip 66 100 Super Hydraulic Oil’
# Formula from page II.F.1-5 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf), but its density = 1.28 g/cm3 which seems high.
# Density = 0.89 g/cm3 for Hy-Gard hydraulic/transmission oil (www.deere.com/en_US/parts/partsinfo/oils_and_lubricants/oil_hydraulic.html).
# Density = 0.873 g/cm3 for ESSO grade 46 anti-wear hydraulic oil www.imperialoil.ca/.../IOCAENINDESHydraulic_Oil_AW.pdf).

from elsa import EMaterial

m239 = EMaterial(name="Oil, Hydraulic", color=(86, 227, 27))
m239.set_density("g/cm3", 0.871000)
m239.add_nuclide("H1", 3.928120e-01)
m239.add_nuclide("H2", 4.517857e-05)
m239.add_nuclide("C12", 4.710952e-01)
m239.add_nuclide("C13", 5.095238e-03)
m239.add_nuclide("O16", 4.750333e-02)
m239.add_nuclide("O17", 1.809524e-05)
m239.add_nuclide("O18", 9.761905e-05)
m239.add_nuclide("P31", 1.190476e-02)
m239.add_nuclide("Cl35", 5.411429e-02)
m239.add_nuclide("Cl37", 1.731429e-02)
