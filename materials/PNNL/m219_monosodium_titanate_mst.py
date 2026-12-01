# 219 - Monosodium Titanate, MST
# Formula from www.osti.gov/bridge/purl.cover.jsp?purl=/881358-Y9ExpG/.
# MST is normally used in a solution:  WSRC-TR-2000-00142, Phase V Simulant Testing of MonosodiumTitanate Adsorption Kinetics, by D. T. Hobbs, M. S. Blume, and H. L. Thacker, Westinghouse Savannah River Company
# Titanate Adsorption Kinetics by D. T. Hobbs, et al, Westinghouse Savannah River Company.  Since it is not used as a solid and a reference for the density as a solid could not be located, 1.0 g/cm3 was assumed.

from elsa import EMaterial

m219 = EMaterial(name="Monosodium Titanate, MST", color=(126, 145, 145))
m219.set_density("g/cm3", 1.000000)
m219.add_nuclide("H1", 1.110983e-01)
m219.add_nuclide("H2", 1.277778e-05)
m219.add_nuclide("O16", 5.542056e-01)
m219.add_nuclide("O17", 2.111111e-04)
m219.add_nuclide("O18", 1.138889e-03)
m219.add_nuclide("Na23", 1.111111e-01)
m219.add_nuclide("Ti46", 1.833333e-02)
m219.add_nuclide("Ti47", 1.653333e-02)
m219.add_nuclide("Ti48", 1.638222e-01)
m219.add_nuclide("Ti49", 1.202222e-02)
m219.add_nuclide("Ti50", 1.151111e-02)
