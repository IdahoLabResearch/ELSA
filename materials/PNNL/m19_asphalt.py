# 19 - Asphalt
# Concise International Chemical Assessment Document 59: Asphalt (Bitumen) at http://www.inchem.org/documents/cicads/cicads/cicad59.htm#2.0., Table 2 of International Programme on Chemical Safety (IPCS)
# Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone  and T. Baumeister III, 10th edition.  Also in Table 2-120 of Perry's Chemical Engineer's Handbook, 8th edition, by Don W. Green and Robert H. Perry, 2008.

from elsa import EMaterial

m19 = EMaterial(name="Asphalt", color=(45, 116, 191))
m19.set_density("g/cm3", 1.300000)
m19.add_nuclide("H1", 5.866772e-01)
m19.add_nuclide("H2", 6.747564e-05)
m19.add_nuclide("C12", 3.982908e-01)
m19.add_nuclide("C13", 4.307805e-03)
m19.add_nuclide("N14", 2.453841e-03)
m19.add_nuclide("N15", 8.964614e-06)
m19.add_nuclide("O16", 1.439827e-03)
m19.add_nuclide("O17", 5.484669e-07)
m19.add_nuclide("O18", 2.958834e-06)
m19.add_nuclide("S32", 6.367509e-03)
m19.add_nuclide("S33", 5.027510e-05)
m19.add_nuclide("S34", 2.848923e-04)
m19.add_nuclide("S36", 6.703347e-07)
m19.add_nuclide("V50", 1.099705e-07)
m19.add_nuclide("V51", 4.387824e-05)
m19.add_nuclide("Ni58", 2.248565e-06)
m19.add_nuclide("Ni60", 8.661388e-07)
m19.add_nuclide("Ni61", 3.765060e-08)
m19.add_nuclide("Ni62", 1.200499e-07)
m19.add_nuclide("Ni64", 3.056902e-08)
