# 243 - P-5 gas
# This density is calculated for T = 20 C and P = 1 atmosphere using the ideal gas law.
# Formula from page 171 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley and Sons, 2000:  P-5 is 95% Ar and 5% CH4.  Assumed to mean volume %.

from elsa import EMaterial

m243 = EMaterial(name="P-5 gas", color=(129, 37, 60))
m243.set_density("g/cm3", 0.001611)
m243.add_nuclide("H1", 1.666475e-01)
m243.add_nuclide("H2", 1.916667e-05)
m243.add_nuclide("C12", 4.122083e-02)
m243.add_nuclide("C13", 4.458333e-04)
m243.add_nuclide("Ar36", 2.641000e-03)
m243.add_nuclide("Ar38", 4.979583e-04)
m243.add_nuclide("Ar40", 7.885277e-01)
