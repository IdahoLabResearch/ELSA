# 59 - Cadmium Zinc Telluride (CZT)
# Density from https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3297127/
# doi: 10.3390/s90503491

from elsa import EMaterial

m59 = EMaterial(name="Cadmium Zinc Telluride (CZT)", color=(50, 0, 150))
m59.set_density("g/cm3", 5.780000)
m59.add_nuclide("Cd106", 4.166667e-03)
m59.add_nuclide("Cd108", 2.966667e-03)
m59.add_nuclide("Cd110", 4.163333e-02)
m59.add_nuclide("Cd111", 4.266667e-02)
m59.add_nuclide("Cd112", 8.043333e-02)
m59.add_nuclide("Cd113", 4.073333e-02)
m59.add_nuclide("Cd114", 9.576667e-02)
m59.add_nuclide("Cd116", 2.496667e-02)
m59.add_nuclide("Zn64", 1.639000e-01)
m59.add_nuclide("Zn66", 9.243333e-02)
m59.add_nuclide("Zn67", 1.346667e-02)
m59.add_nuclide("Zn68", 6.150000e-02)
m59.add_nuclide("Zn70", 2.033333e-03)
m59.add_nuclide("Te120", 3.000000e-04)
m59.add_nuclide("Te122", 8.500000e-03)
m59.add_nuclide("Te123", 2.966667e-03)
m59.add_nuclide("Te124", 1.580000e-02)
m59.add_nuclide("Te125", 2.356667e-02)
m59.add_nuclide("Te126", 6.280000e-02)
m59.add_nuclide("Te128", 1.058000e-01)
m59.add_nuclide("Te130", 1.136000e-01)
