# 297 - Rock, Limestone
# The weight fractions and densities are from H. Blatt and E.G. Ehlers, 'Petrology Igneous, Sedimentary, and Metamorphic', W.H. Freemand and Co., 1982.

from elsa import EMaterial

m297 = EMaterial(name="Rock, Limestone", color=(74, 60, 42))
m297.set_density("g/cm3", 2.600000)
m297.add_nuclide("C12", 1.879791e-01)
m297.add_nuclide("C13", 2.033131e-03)
m297.add_nuclide("O16", 6.018562e-01)
m297.add_nuclide("O17", 2.292625e-04)
m297.add_nuclide("O18", 1.236811e-03)
m297.add_nuclide("Si28", 1.536312e-02)
m297.add_nuclide("Si29", 7.804583e-04)
m297.add_nuclide("Si30", 5.150858e-04)
m297.add_nuclide("Ca40", 1.841945e-01)
m297.add_nuclide("Ca42", 1.229344e-03)
m297.add_nuclide("Ca43", 2.565092e-04)
m297.add_nuclide("Ca44", 3.963541e-03)
m297.add_nuclide("Ca46", 7.600271e-06)
m297.add_nuclide("Ca48", 3.553127e-04)
