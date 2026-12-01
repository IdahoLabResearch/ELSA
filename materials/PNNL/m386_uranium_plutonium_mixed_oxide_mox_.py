# 386 - Uranium-Plutonium, Mixed Oxide (MOX)
# Density from (4 wt% PuO2, 96 wt% UO2) MOX from American Nuclear Society Light Water Reactor Mixed Oxide Benchmark I by J. C. Gemin and R. T. Primm, III, July 22, 1997, at https://www.researchgate.net/publication/242734898_American_Nuclear_Society_Light_Water_Reactor_Mixed_Oxide_Benchmark_I
# Weight fractions based on MOX with 3.0 wt% fissile Pu in heavy metal from 'A Nondestructive Method for Discriminating MOX Fuel from LEU Fuel for Safeguards Purposes' by C. Willman, et al, April 10, 2006, at http://www.sciencedirect.com/, at the direct link  https://www.sciencedirect.com/science/article/pii/S0306454906000727, ANNALS OF NUCLEAR ENERGY Volume: 33 Issue: 9  Pages: 766-773 DOI: 10.1016/j.anucene.2006.04.006 Published: JUN 2006

from elsa import EMaterial

m386 = EMaterial(name="Uranium-Plutonium, Mixed Oxide (MOX)", color=(236, 40, 40))
m386.set_density("g/cm3", 11.000000)
m386.add_nuclide("O16", 6.650464e-01)
m386.add_nuclide("O17", 2.533332e-04)
m386.add_nuclide("O18", 1.366666e-03)
m386.add_nuclide("Pu238", 3.895016e-04)
m386.add_nuclide("Pu239", 8.486552e-03)
m386.add_nuclide("Pu240", 4.032445e-03)
m386.add_nuclide("Pu241", 1.461641e-03)
m386.add_nuclide("Pu242", 1.103185e-03)
m386.add_nuclide("U234", 3.847220e-06)
m386.add_nuclide("U235", 8.047905e-04)
m386.add_nuclide("U236", 0.000000e00)
m386.add_nuclide("U238", 3.170516e-01)
