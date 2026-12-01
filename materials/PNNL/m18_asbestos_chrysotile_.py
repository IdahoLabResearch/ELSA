# 18 - Asbestos (Chrysotile)
# Wikiopedia (chrysolite) says 'Chrysotile or white asbestos is the most commonly encountered form of asbestos, accounting for approximately 95% of the asbestos in the United States and a similar proportion in other countries.'
# WebMineral.com lists density of 2.53 g/cm3 for chrysotile.
# MatWeb.com lists density range of 2.00-2.80 g/cm3 for 'asbestos.'
# PubChem.ncbi.nlm.nih.gov lists density range of 2.2-2.6 g/cm3 for chrysotile.

from elsa import EMaterial

m18 = EMaterial(name="Asbestos (Chrysotile)", color=(152, 131, 120))
m18.set_density("g/cm3", 2.530000)
m18.add_nuclide("H1", 2.221967e-01)
m18.add_nuclide("H2", 2.555556e-05)
m18.add_nuclide("O16", 4.987850e-01)
m18.add_nuclide("O17", 1.900000e-04)
m18.add_nuclide("O18", 1.025000e-03)
m18.add_nuclide("Mg24", 1.316500e-01)
m18.add_nuclide("Mg25", 1.666667e-02)
m18.add_nuclide("Mg26", 1.835000e-02)
m18.add_nuclide("Si28", 1.024700e-01)
m18.add_nuclide("Si29", 5.205556e-03)
m18.add_nuclide("Si30", 3.435556e-03)
