# 304 - Salt Water (T=0 C)
# The density of NaCl in water is calculated using Eqn. 4.3.1 from ORNL/CDIAC-74:
# DOE (1994) Handbook of Methods for the Analysis of the Various Parameters  of the Carbon Dioxide System in Sea Water
# Version 2 by A. G. Dickson and C Goyet, eds. (https://www.osti.gov/servlets/purl/10107773), the equation is valid from a molality in mols (NaCL)/(kg H2O) of 0.1 to concentration and temperature range of 0 to 40.
# This density is calculated at T = 0 C assuming a saturated solution, with 26.28 wt% salts based on page 8-116 of the Handbook of Chemistry and Physics, 89th edition.

from elsa import EMaterial

m304 = EMaterial(name="Salt Water (T=0 C)", color=(221, 242, 21))
m304.set_density("g/cm3", 1.209865)
m304.add_nuclide("H1", 6.210793e-01)
m304.add_nuclide("H2", 7.143233e-05)
m304.add_nuclide("O16", 3.098334e-01)
m304.add_nuclide("O17", 1.180235e-04)
m304.add_nuclide("O18", 6.367056e-04)
m304.add_nuclide("Na23", 3.412980e-02)
m304.add_nuclide("Cl35", 2.585793e-02)
m304.add_nuclide("Cl37", 8.273446e-03)
