# 290 - Quartz
# Natural mineral.
# WebMineral.com lists density as 2.6-2.65 g/cm3 with an average=2.62 g/cm3.
# MatWeb.com lists density of 2.65 g/cm3.'
# PubChem.ncbi.nlm.nih.gov lists densities of 2.20, 2.2, 2.3 and 2.6 g/cm3.

from elsa import EMaterial

m290 = EMaterial(name="Quartz", color=(1, 157, 92))
m290.set_density("g/cm3", 2.620000)
m290.add_nuclide("O16", 6.650467e-01)
m290.add_nuclide("O17", 2.533333e-04)
m290.add_nuclide("O18", 1.366667e-03)
m290.add_nuclide("Si28", 3.074100e-01)
m290.add_nuclide("Si29", 1.561667e-02)
m290.add_nuclide("Si30", 1.030667e-02)
