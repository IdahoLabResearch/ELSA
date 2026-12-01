# 153 - Glass Scintillator, Li Doped  (GS10, GS20, GS30)
# Weight fractions derived from 'pe2bz.philpem.me.uk/Comm01/- - Ion-Photon-RF/- - Scintillation/Site-005/g_scint.htm' which lists the weight percents of the components at the time of melt as SiO2/MgO/Al2O3/Li2O/Ce2O3 56/4/18/18/4 with density of 2.50 g/mL.
# Density=2.48 for type NE905 = GS20 on page 548 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.

from elsa import EMaterial

m153 = EMaterial(
    name="Glass Scintillator, Li Doped  (GS10, GS20, GS30)", color=(204, 254, 70)
)
m153.set_density("g/cm3", 2.500000)
m153.add_nuclide("Li6", 1.586795e-02)
m153.add_nuclide("Li7", 1.931960e-01)
m153.add_nuclide("O16", 5.442201e-01)
m153.add_nuclide("O17", 2.073074e-04)
m153.add_nuclide("O18", 1.118369e-03)
m153.add_nuclide("Mg24", 1.365505e-02)
m153.add_nuclide("Mg25", 1.728706e-03)
m153.add_nuclide("Mg26", 1.903305e-03)
m153.add_nuclide("Al27", 6.150246e-02)
m153.add_nuclide("Si28", 1.497287e-01)
m153.add_nuclide("Si29", 7.606336e-03)
m153.add_nuclide("Si30", 5.020019e-03)
m153.add_nuclide("Ce136", 7.854487e-06)
m153.add_nuclide("Ce138", 1.065663e-05)
m153.add_nuclide("Ce140", 3.755294e-03)
m153.add_nuclide("Ce142", 4.718636e-04)
