# fmt: off
import elsa

MRG = elsa.MultiRegionGenerator
RG = elsa.RegionGenerator

# --- Two ways to import materials
# # - First the automatic approach
from models.simple_model.materials import *

# - Or the manual way
# materials:EMaterials = EMaterials.from_xml("/Users/fernpa/PROJECTS/ELSA/models/simple_model/materials/materials.xml")
# uo2        = materials.get("uo2")
# zircaloy4  = materials.get("zircaloy4")
# water      = materials.get("water")

from models.simple_model.options import eParameters

pitch = eParameters.get("pitch").value

pin_radii = [0.3975, 0.4125, 0.4750]
pin_z0s = [-183.6, -184.1, -185.6]
pin_z1s = [+183.6, +198.9, +199.4]
pin_fills = [uo2, void, zircaloy4, water]
pin_names = ["fuel", "gap", "clad", "water"]
pin_regions = MRG.ZRods(r=pin_radii, z0=pin_z0s, z1=pin_z1s)
pin_submodel = elsa.OnionSubmodel(pin_fills, pin_regions, names_cell=pin_names, name_submodel="fuel_pin")
pin_universe = pin_submodel.universe

channel_radii = [0.5725, 0.6125]
channel_z0s = [-185.6, -185.6]
channel_z1s = [+199.4, +199.4]
channel_fills = [water, zircaloy4, water]
channel_names = ["water", "clad", "water"]
channel_regions = MRG.ZRods(r=channel_radii, z0=channel_z0s, z1=channel_z1s)
channel_submodel = elsa.OnionSubmodel(channel_fills, channel_regions, names_cell=channel_names, name_submodel="channel")
channel_universe = channel_submodel.universe

water_submodel = elsa.HomogeneousSubmodel(water)
water_universe = water_submodel.universe

grid_pin_fills = [uo2, void, zircaloy4, zircaloy4]
grid_pin_submodel = elsa.OnionSubmodel(grid_pin_fills, pin_regions, names_cell=pin_names, name_submodel="grid_fuel_pin")
grid_pin_universe = grid_pin_submodel.universe

grid_channel_fills = [water, zircaloy4, zircaloy4]
grid_channel_submodel = elsa.OnionSubmodel(grid_channel_fills,channel_regions,names_cell=channel_names,name_submodel="grid_channel")
grid_channel_universe = grid_channel_submodel.universe

# Assembly map
assembly_map  = "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 02 01 01 02 01 01 02 01 01 01 01 01\n"
assembly_map += "01 01 01 02 01 01 01 01 01 01 01 01 01 02 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 02 01 01 02 01 01 02 01 01 02 01 01 02 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 02 01 01 02 01 01 02 01 01 02 01 01 02 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 02 01 01 02 01 01 02 01 01 02 01 01 02 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 02 01 01 01 01 01 01 01 01 01 02 01 01 01\n"
assembly_map += "01 01 01 01 01 02 01 01 02 01 01 02 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
assembly_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01"
# fmt: on

pitch = 1.26
assembly_lattice = elsa.LatticeManager.RectLattice2D(
    pitch, assembly_map, [water_universe, pin_universe, channel_universe]
)
grid_assembly_lattice = elsa.LatticeManager.RectLattice2D(
    pitch, assembly_map, [water_universe, grid_pin_universe, grid_channel_universe]
)

full_assembly_zs = [
    -180.0,
    -175.0,
    -108.0,
    -103.0,
    -36.0,
    -31.0,
    +36.0,
    +41.0,
    +108.0,
    +113.0,
    +180.0,
    +185.0,
]
full_assembly_fills = [
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
    grid_assembly_lattice,
    assembly_lattice,
]
full_assembly_regions = MRG.ZSlices(full_assembly_zs)
full_assembly_names = [
    "layer01",
    "grid01",
    "layer02",
    "grid02",
    "layer03",
    "grid03",
    "layer04",
    "grid04",
    "layer05",
    "grid05",
    "layer06",
    "grid06",
    "layer07",
]
full_assembly_submodel = elsa.PeasSubmodel(
    full_assembly_fills,
    full_assembly_regions,
    water_universe,
    None,
    "assembly",
    full_assembly_names,
)
full_assembly_universe = full_assembly_submodel.universe

# fmt: off
core_map  = "00 00 00 00 00 00 01 01 01 00 00 00 00 00 00\n"
core_map += "00 00 00 00 01 01 01 01 01 01 01 00 00 00 00\n"
core_map += "00 00 00 01 01 01 01 01 01 01 01 01 00 00 00\n"
core_map += "00 00 01 01 01 01 01 01 01 01 01 01 01 00 00\n"
core_map += "00 01 01 01 01 01 01 01 01 01 01 01 01 01 00\n"
core_map += "00 01 01 01 01 01 01 01 01 01 01 01 01 01 00\n"
core_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
core_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
core_map += "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01\n"
core_map += "00 01 01 01 01 01 01 01 01 01 01 01 01 01 00\n"
core_map += "00 01 01 01 01 01 01 01 01 01 01 01 01 01 00\n"
core_map += "00 00 01 01 01 01 01 01 01 01 01 01 01 00 00\n"
core_map += "00 00 00 01 01 01 01 01 01 01 01 01 00 00 00\n"
core_map += "00 00 00 00 01 01 01 01 01 01 01 00 00 00 00\n"
core_map += "00 00 00 00 00 00 01 01 01 00 00 00 00 00 00"
# fmt: on
macro_pitch = 17 * pitch + 0.08
core_lattice = elsa.LatticeManager.RectLattice2D(
    macro_pitch, core_map, [water_universe, full_assembly_universe]
)

core_radius = 15 * macro_pitch / 2 + 3.75
core_region = RG.ZRod(r=core_radius, z0=-185.6, z1=+199.4)
inner_core = elsa.openmc.Cell(fill=core_lattice, region=core_region)
outer_core = elsa.openmc.Cell(fill=water_universe, region=~core_region)
universe = elsa.openmc.Universe(cells=[inner_core, outer_core])

geometry = elsa.GeometryManager.universe_only(universe)

model = elsa.EModel(geometry, materials, None, None, None, None)
model.export_to_model_xml("models/simple_model/geometries/core.xml")
