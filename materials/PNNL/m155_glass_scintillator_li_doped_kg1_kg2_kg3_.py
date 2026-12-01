# 155 - Glass Scintillator, Li Doped  (KG1, KG2, KG3)
# Weight fractions derived from 'pe2bz.philpem.me.uk/Comm01/- - Ion-Photon-RF/- - Scintillation/Site-005/g_scint.htm' which lists the weight percents of the components at the time of melt as SiO2/Li2O/Ce2O3 74/21/5 with density of 2.42 g/mL.
# Density=2.674 for type NE908 = KG2 on page 548 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.

from elsa import EMaterial

m155 = EMaterial(
    name="Glass Scintillator, Li Doped  (KG1, KG2, KG3)", color=(245, 191, 167)
)
m155.set_density("g/cm3", 2.420000)
m155.add_nuclide("Li6", 1.809270e-02)
m155.add_nuclide("Li7", 2.202828e-01)
m155.add_nuclide("O16", 5.454348e-01)
m155.add_nuclide("O17", 2.077701e-04)
m155.add_nuclide("O18", 1.120865e-03)
m155.add_nuclide("Si28", 1.933680e-01)
m155.add_nuclide("Si29", 9.823247e-03)
m155.add_nuclide("Si30", 6.483133e-03)
m155.add_nuclide("Ce136", 9.595257e-06)
m155.add_nuclide("Ce138", 1.301843e-05)
m155.add_nuclide("Ce140", 4.587570e-03)
m155.add_nuclide("Ce142", 5.764416e-04)
