# 44 - Boron Fluoride (BF3)
# The density is calculated for 20C and 1.0 atmosphere using a Van der Waals equation of state.
# Density = 0.002771 g/cm3 at http://www.matweb.com/search/DataSheet.aspx?MatGUID=d5db4876db3f4107aa3340d0f3ceb633 is evidently for 25C and 1.0 atmosphere.

from elsa import EMaterial

m44 = EMaterial(name="Boron Fluoride (BF3)", color=(245, 10, 245))
m44.set_density("g/cm3", 0.002831)
m44.add_nuclide("B10", 4.975000e-02)
m44.add_nuclide("B11", 2.002500e-01)
m44.add_nuclide("F19", 7.500000e-01)
