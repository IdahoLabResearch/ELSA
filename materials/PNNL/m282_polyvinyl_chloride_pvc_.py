# 282 - Polyvinyl Chloride (PVC)
# Density = 1.406 g/cm3 from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html, 1.38 g/cm3 at www.bpf.co.uk/Plastipedia/Polymers/PVC.aspx,
# Density range of 1.35 to 1.52 g/cm3 is listed at www.matweb.com/search/DataSheet.aspx?MatGUID=0fc1831d51e447879a5ae9ee7f3dc0bb
# Density of 1.30 g/cm3 at physics.nist.gov/cgi-bin/Star/compos.pl?matno=232.
# Density = 1.39 g/cm3 in en.wikipedia.org/wiki/Polyvinyl_chloride.

from elsa import EMaterial

m282 = EMaterial(name="Polyvinyl Chloride (PVC)", color=(20, 64, 139))
m282.set_density("g/cm3", 1.406000)
m282.add_nuclide("H1", 4.999425e-01)
m282.add_nuclide("H2", 5.750000e-05)
m282.add_nuclide("C12", 3.297667e-01)
m282.add_nuclide("C13", 3.566667e-03)
m282.add_nuclide("Cl35", 1.262667e-01)
m282.add_nuclide("Cl37", 4.040000e-02)
