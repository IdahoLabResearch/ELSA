# 130 - Eye Lens (ICRP)
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=156.
# See also The International Commission on Radiological Protection,ICRP PUBLICATION 89,Basic Anatomical and Physiological Data for Use in Radiological Protection: Refence Values, J. Valentin, Editor, 2003 ICRP Published by Elsevier Science Ltd., which gives a density from 1.022 to 1.030.

from elsa import EMaterial

m130 = EMaterial(name="Eye Lens (ICRP)", color=(242, 235, 96))
m130.set_density("g/cm3", 1.100000)
m130.add_nuclide("H1", 6.182494e-01)
m130.add_nuclide("H2", 7.110686e-05)
m130.add_nuclide("C12", 1.001763e-01)
m130.add_nuclide("C13", 1.083480e-03)
m130.add_nuclide("N14", 2.379075e-02)
m130.add_nuclide("N15", 8.691470e-05)
m130.add_nuclide("O16", 2.559186e-01)
m130.add_nuclide("O17", 9.748596e-05)
m130.add_nuclide("O18", 5.259111e-04)
