# 224 - Muscle, Striated
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=202.
# See also The International Commission on Radiological Protection,ICRP PUBLICATION 89,Basic Anatomical and Physiological Data for Use in Radiological Protection: Refence Values, J. Valentin, Editor, 2003 ICRP Published by Elsevier Science Ltd.

from elsa import EMaterial

m224 = EMaterial(name="Muscle, Striated", color=(249, 124, 124))
m224.set_density("g/cm3", 1.040000)
m224.add_nuclide("H1", 6.330201e-01)
m224.add_nuclide("H2", 7.280568e-05)
m224.add_nuclide("C12", 6.338671e-02)
m224.add_nuclide("C13", 6.855734e-04)
m224.add_nuclide("N14", 1.557663e-02)
m224.add_nuclide("N15", 5.690607e-05)
m224.add_nuclide("O16", 2.843798e-01)
m224.add_nuclide("O17", 1.083276e-04)
m224.add_nuclide("O18", 5.843987e-04)
m224.add_nuclide("Na23", 2.177134e-04)
m224.add_nuclide("Mg24", 4.066561e-05)
m224.add_nuclide("Mg25", 5.148198e-06)
m224.add_nuclide("Mg26", 5.668166e-06)
m224.add_nuclide("P31", 4.039855e-04)
m224.add_nuclide("S32", 9.266433e-04)
m224.add_nuclide("S33", 7.316375e-06)
m224.add_nuclide("S34", 4.145946e-05)
m224.add_nuclide("S36", 9.755167e-08)
m224.add_nuclide("K39", 4.476924e-04)
m224.add_nuclide("K40", 5.616672e-08)
m224.add_nuclide("K41", 3.230882e-05)
