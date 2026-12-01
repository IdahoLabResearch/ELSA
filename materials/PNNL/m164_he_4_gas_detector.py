# 164 - He-4 gas detector
# Density at 200 bar from https://inis.iaea.org/collection/NCLCollectionStore/_Public/48/103/48103866.pdf
# Pressures may vary, literature shows a range from 150 to 200 barr, pressures of 150 and 180 bar of 150 and 180 bar are also mentioned in https://www.researchgate.net/publication/322361348_Timing_Characterization_of_Helium-4_Fast_Neutron_Detector_with_EJ-309_Organic_Liquid_Scintillator.

from elsa import EMaterial

m164 = EMaterial(name="He-4 gas detector", color=(143, 26, 87))
m164.set_density("g/cm3", 0.030000)
m164.add_nuclide("He4", 1.000000e00)
