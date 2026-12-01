# 154 - Glass Scintillator, Li Doped  (GSF1, GSF2, and GSF3)
# Weight fractions derived from 'pe2bz.philpem.me.uk/Comm01/- - Ion-Photon-RF/- - Scintillation/Site-005/g_scint.htm' which lists the weight percents of the components at the time of melt as SiO2/Al2O3/Li2O/NaO2/Ce2O3 67/18/10/2.4/2.4 with density of 2.42 g/mL.

from elsa import EMaterial

m154 = EMaterial(
    name="Glass Scintillator, Li Doped  (GSF1, GSF2, and GSF3)", color=(104, 15, 75)
)
m154.set_density("g/cm3", 2.420000)
m154.add_nuclide("Li6", 9.402819e-03)
m154.add_nuclide("Li7", 1.144815e-01)
m154.add_nuclide("O16", 5.847968e-01)
m154.add_nuclide("O17", 2.227641e-04)
m154.add_nuclide("O18", 1.201754e-03)
m154.add_nuclide("Na23", 1.438911e-02)
m154.add_nuclide("Al27", 6.560026e-02)
m154.add_nuclide("Si28", 1.910750e-01)
m154.add_nuclide("Si29", 9.706757e-03)
m154.add_nuclide("Si30", 6.406252e-03)
m154.add_nuclide("Ce136", 5.026523e-06)
m154.add_nuclide("Ce138", 6.819769e-06)
m154.add_nuclide("Ce140", 2.403221e-03)
m154.add_nuclide("Ce142", 3.019718e-04)
