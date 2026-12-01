# 284 - Polyvinylidene Chloride (PVDC)
# Abbreviated as PVDC and also called saran (en.wikipedia.org/wiki/Plastics).
# Density = 1.70 g/cm3 from physics.nist.gov/cgi-bin/Star/compos.pl?matno=233.
# Density of 1.21 and 1.2129 g/cm3 listed by NIH PubChem.
# Density of 1.60 g/cm3 listed by MatWeb.com

from elsa import EMaterial

m284 = EMaterial(name="Polyvinylidene Chloride (PVDC)", color=(198, 123, 254))
m284.set_density("g/cm3", 1.700000)
m284.add_nuclide("H1", 3.332950e-01)
m284.add_nuclide("H2", 3.833333e-05)
m284.add_nuclide("C12", 3.297667e-01)
m284.add_nuclide("C13", 3.566667e-03)
m284.add_nuclide("Cl35", 2.525333e-01)
m284.add_nuclide("Cl37", 8.080000e-02)
