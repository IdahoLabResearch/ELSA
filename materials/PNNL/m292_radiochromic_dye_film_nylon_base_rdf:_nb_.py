# 292 - Radiochromic Dye Film, Nylon Base  (RDF: NB)
# physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html

from elsa import EMaterial

m292 = EMaterial(
    name="Radiochromic Dye Film, Nylon Base  (RDF: NB)", color=(128, 56, 165)
)
m292.set_density("g/cm3", 1.080000)
m292.add_nuclide("H1", 5.889959e-01)
m292.add_nuclide("H2", 6.774232e-05)
m292.add_nuclide("C12", 3.137854e-01)
m292.add_nuclide("C13", 3.393818e-03)
m292.add_nuclide("N14", 4.096063e-02)
m292.add_nuclide("N15", 1.496414e-04)
m292.add_nuclide("O16", 5.251895e-02)
m292.add_nuclide("O17", 2.000581e-05)
m292.add_nuclide("O18", 1.079261e-04)
