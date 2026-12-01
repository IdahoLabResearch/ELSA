# 305 - Salt Water (T=20 C)
# The density of NaCl in water is calculated using Eqn. 4.3.1 from ORNL/CDIAC-74:
# DOE (1994) Handbook of Methods for the Analysis of the Various Parameters  of the Carbon Dioxide System in Sea Water
# also from https://www.crystals.saint-gobain.com/products/zns-and-lif-based-neutron-detectors, which also lists a mixture ZnS(Ag)+Li with variable Li content

from elsa import EMaterial

m305 = EMaterial(name="Salt Water (T=20 C)", color=(28, 42, 8))
m305.set_density("g/cm3", 1.022394)
m305.add_nuclide("H1", 6.618213e-01)
m305.add_nuclide("H2", 7.611820e-05)
m305.add_nuclide("O16", 3.301569e-01)
m305.add_nuclide("O17", 1.257652e-04)
m305.add_nuclide("O18", 6.784703e-04)
m305.add_nuclide("Na23", 3.570597e-03)
m305.add_nuclide("Cl35", 2.705292e-03)
m305.add_nuclide("Cl37", 8.655793e-04)
