# 240 - Oil, Lard
# Density and formula from page II.F.1-5 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).
# MatWeb www.matweb.com also lists density of 0.915 g/cm3

from elsa import EMaterial

m240 = EMaterial(name="Oil, Lard", color=(147, 205, 204))
m240.set_density("g/cm3", 0.915000)
m240.add_nuclide("H1", 6.206183e-01)
m240.add_nuclide("H2", 7.137931e-05)
m240.add_nuclide("C12", 3.411379e-01)
m240.add_nuclide("C13", 3.689655e-03)
m240.add_nuclide("O16", 3.439897e-02)
m240.add_nuclide("O17", 1.310345e-05)
m240.add_nuclide("O18", 7.068966e-05)
