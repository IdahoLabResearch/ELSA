# 152 - Glass Scintillator, Li Doped  (GS1, GS2, GS3)
# Weight fractions derived from 'pe2bz.philpem.me.uk/Comm01/- - Ion-Photon-RF/- - Scintillation/Site-005/g_scint.htm' which lists the weight percents of the components at the time of melt as SiO2/MgO/Al2O3/Li2O/Ce2O3 55/24/11/6/4 with density of 2.66 g/mL.
# Density=2.6 on page 548 of Knoll for type NE902 = GS2.

from elsa import EMaterial

m152 = EMaterial(
    name="Glass Scintillator, Li Doped  (GS1, GS2, GS3)", color=(161, 145, 134)
)
m152.set_density("g/cm3", 2.660000)
m152.add_nuclide("Li6", 5.909431e-03)
m152.add_nuclide("Li7", 7.194869e-02)
m152.add_nuclide("O16", 5.799555e-01)
m152.add_nuclide("O17", 2.209199e-04)
m152.add_nuclide("O18", 1.191805e-03)
m152.add_nuclide("Mg24", 9.153869e-02)
m152.add_nuclide("Mg25", 1.158864e-02)
m152.add_nuclide("Mg26", 1.275910e-02)
m152.add_nuclide("Al27", 4.199182e-02)
m152.add_nuclide("Si28", 1.642971e-01)
m152.add_nuclide("Si29", 8.346420e-03)
m152.add_nuclide("Si30", 5.508459e-03)
m152.add_nuclide("Ce136", 8.775442e-06)
m152.add_nuclide("Ce138", 1.190614e-05)
m152.add_nuclide("Ce140", 4.195610e-03)
m152.add_nuclide("Ce142", 5.271906e-04)
