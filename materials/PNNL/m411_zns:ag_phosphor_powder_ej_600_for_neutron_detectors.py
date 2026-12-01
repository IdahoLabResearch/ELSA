# 411 - ZnS:Ag PHOSPHOR POWDER EJ-600 for Neutron Detectors
# Density and formula from https://eljentechnology.com/23-products/zinc-sulfide-coated
#  also from https://www.crystals.saint-gobain.com/products/zns-and-lif-based-neutron-detectors, which also lists a mixture ZnS(Ag)+Li with variable Li content

from elsa import EMaterial

m411 = EMaterial(
    name="ZnS:Ag PHOSPHOR POWDER EJ-600 for Neutron Detectors", color=(107, 102, 208)
)
m411.set_density("g/cm3", 4.090000)
m411.add_nuclide("Zn64", 2.458500e-01)
m411.add_nuclide("Zn66", 1.386500e-01)
m411.add_nuclide("Zn67", 2.020000e-02)
m411.add_nuclide("Zn68", 9.225000e-02)
m411.add_nuclide("Zn70", 3.050000e-03)
m411.add_nuclide("S32", 4.749500e-01)
m411.add_nuclide("S33", 3.750000e-03)
m411.add_nuclide("S34", 2.125000e-02)
m411.add_nuclide("S36", 5.000000e-05)
