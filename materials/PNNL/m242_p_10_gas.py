# 242 - P-10 gas
# This density is calculated for T = 20 C and P = 1 atmosphere using the ideal gas law.
# Formula from page 171 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley and Sons, 2000:  P-10 is 90% Ar and 10% CH4.  This is assumed to mean volume %.

from elsa import EMaterial

m242 = EMaterial(name="P-10 gas", color=(105, 99, 234))
m242.set_density("g/cm3", 0.001561)
m242.add_nuclide("H1", 2.856814e-01)
m242.add_nuclide("H2", 3.285714e-05)
m242.add_nuclide("C12", 7.066429e-02)
m242.add_nuclide("C13", 7.642857e-04)
m242.add_nuclide("Ar36", 2.144571e-03)
m242.add_nuclide("Ar38", 4.043571e-04)
m242.add_nuclide("Ar40", 6.403082e-01)
