# 275 - Polyethylene, Non-borated
# Density = 0.93 g/cm3 from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html.
# High density polyethylene (HDPE) is 0.944 to 0.965 g/cm3 (www.bpf.co.uk/Plastipedia/Polymers/HDPE.aspx).  Low density polyethylene (LDPE) is 0.917 to 0.930 g/cm3 (www.bpf.co.uk/Plastipedia/Polymers/LDPE.aspx).
# Formula www.plasticmoulding.ca/polymers/polyethylene.htm, with low-density (defined as 0.910-0.40 g/cm3) and high density (defined as anything above 0.941 g/cm3) versions having different amounts of long chains.
# MatWeb www.matweb.com has molded HDPE = 0.918-1.05 g/cm3 and MDPE = 0.926-0.95.
# Density = 0.94 g/cm3 at physics.nist.gov/cgi-bin/Star/compos.pl?matno=221.

from elsa import EMaterial

m275 = EMaterial(name="Polyethylene, Non-borated", color=(212, 116, 158))
m275.set_density("g/cm3", 0.930000)
m275.add_nuclide("H1", 6.665900e-01)
m275.add_nuclide("H2", 7.666667e-05)
m275.add_nuclide("C12", 3.297667e-01)
m275.add_nuclide("C13", 3.566667e-03)
