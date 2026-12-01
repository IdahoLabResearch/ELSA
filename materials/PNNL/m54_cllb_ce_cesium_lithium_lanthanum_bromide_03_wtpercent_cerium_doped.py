# 54 - CLLB(Ce) - Cesium Lithium Lanthanum Bromide - 0.3 wt% Cerium doped
#  Formula is Cs2LiLaBr6(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Material information from https://www.crystals.saint-gobain.com/sites/imdf.crystals.com/files/documents/cllb-material-data-sheet.pdf
#  Dopant (aka Activator) added per St Gobain email communication indicating final weight percent of 0.3% Ce in the final crystal

from elsa import EMaterial

m54 = EMaterial(
    name="CLLB(Ce) - Cesium Lithium Lanthanum Bromide - 0.3 wt% Cerium doped",
    color=(223, 234, 166),
)
m54.set_density("g/cm3", 4.200000)
m54.add_nuclide("Cs133", 1.999398e-01)
m54.add_nuclide("Li6", 7.587715e-03)
m54.add_nuclide("Li7", 9.238218e-02)
m54.add_nuclide("La138", 8.878327e-05)
m54.add_nuclide("La139", 9.988112e-02)
m54.add_nuclide("Br79", 3.040485e-01)
m54.add_nuclide("Br81", 2.957709e-01)
m54.add_nuclide("Ce136", 5.568494e-07)
m54.add_nuclide("Ce138", 7.555092e-07)
m54.add_nuclide("Ce140", 2.662342e-04)
m54.add_nuclide("Ce142", 3.345311e-05)
