# 313 - Silicon Dioxide (Alpha-quartz)
# Density of SiO2 for alpha-quartz = 2.648 g/cm3 in CRC Handbook of Chemistry and Physics, 89th Edition (www.hbcpnetbase.com/), page 4-88, and at www.matweb.com/search/DataSheet.aspx?MatGUID=d5c906beded84f18a394afec8735c2a4.
# Note that there are 12 minerals listed for SiO2 at MatWeb.com.
# CRC 100th edition (Internet Version 2019) also states density of 2.648 g/cm3 for alpha-quartz and lists a total of five versions of SiO2.
# AmericanElements.com lists a density of 2533 kg/m3.

from elsa import EMaterial

m313 = EMaterial(name="Silicon Dioxide (Alpha-quartz)", color=(83, 44, 10))
m313.set_density("g/cm3", 2.648000)
m313.add_nuclide("O16", 6.650467e-01)
m313.add_nuclide("O17", 2.533333e-04)
m313.add_nuclide("O18", 1.366667e-03)
m313.add_nuclide("Si28", 3.074100e-01)
m313.add_nuclide("Si29", 1.561667e-02)
m313.add_nuclide("Si30", 1.030667e-02)
