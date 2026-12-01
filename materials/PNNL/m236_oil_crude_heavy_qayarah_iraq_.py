# 236 - Oil, Crude (Heavy, Qayarah, Iraq)
# Weight fractions from Table 4.1 of Handbook of Petroleum Analysis by James G. Speight, 2001 by John Wiley and Sons, ISBN 0-471-36167-4 on Knovel Database.
# Density range for heavy oil is 0.92 to 1.02 g/cm3 (meeting.helcom.fi/c/document_library/get_file?folderId=74984...pdf).

from elsa import EMaterial

m236 = EMaterial(name="Oil, Crude (Heavy, Qayarah, Iraq)", color=(138, 114, 178))
m236.set_density("g/cm3", 0.970000)
m236.add_nuclide("H1", 5.899689e-01)
m236.add_nuclide("H2", 6.785422e-05)
m236.add_nuclide("C12", 3.875837e-01)
m236.add_nuclide("C13", 4.192000e-03)
m236.add_nuclide("N14", 2.903370e-03)
m236.add_nuclide("N15", 1.060687e-05)
m236.add_nuclide("S32", 1.450844e-02)
m236.add_nuclide("S33", 1.145524e-04)
m236.add_nuclide("S34", 6.491301e-04)
m236.add_nuclide("S36", 1.527365e-06)
