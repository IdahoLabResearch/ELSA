# fmt: off
import elsa

MRG = elsa.MultiRegionGenerator
MTG = elsa.MultiTransformGenerator
MCG = elsa.MultiCombineGenerator

# Materials
from models.simple_model.materials import *

# Vessel definition
core_r = [165.0, 168.0]
core_z0 = [10.0, 10.0]
core_z1 = [640.0, 650.0]
core_regions = MRG.ZRods(r=core_r, z0=core_z0, z1=core_z1)

rInner = [0.0, 185.0, 185.0, 180.0, 180.0, 175.0, 175.0, 0.0]
zInner = [-120.0, +0.0, +500.0, +530.0, +630.0, +660.0, +760.0, +820.0]
pointsInner = list(zip(rInner, zInner))
sketchInner = elsa.Sketch(pointsInner)
sketchInner.add_curve(0, 1, tangent_to=0, tangent_direction=(1.0, 0.0), operation="ADD")
sketchInner.add_curve(-2, -1, tangent_to=-1, tangent_direction=(1.0, 0.0), operation="ADD")
regionInner = elsa.ParametricTools.ZRevolvedRegion(sketchInner)

rOuter = [0.0, 185.0, 195.0, 195.0, 200.0, 200.0, 195.0, 195.0, 200.0, 200.0, 205.0, 205.0, 177.0, 0.0]
zOuter = [-130.0, -23.52, -23.52, +530.0, +535.0, +555.0, +560.0, +635.0, +640.0, +660.0, +660.0, +780.0, +780.0, +830.0]
pointsOuter = list(zip(rOuter, zOuter))
sketchOuter = elsa.Sketch(pointsOuter)
sketchOuter.add_curve(0, 1, tangent_to=0, tangent_direction=(1.0, 0.0), operation="ADD")
sketchOuter.add_curve(-2, -1, tangent_to=-1, tangent_direction=(1.0, 0.0), operation="ADD")
regionOuter = elsa.ParametricTools.ZRevolvedRegion(sketchOuter)

vessel_submodel = elsa.OnionSubmodel([water, steel, water, steel, void], [*core_regions, regionInner, regionOuter])
vessel_universe = vessel_submodel.universe

# Inlet Nozzles

limitInlet = -elsa.openmc.ZCylinder(r=180.0)

rInnerNozzleIn = [0.0, 20.0, 20.0, 25.0, 0.0]
zInnerNozzleIn = [0.0, 0.0, 70.0, 100.0, 100.0]
pointsInnerNozzleIn = list(zip(rInnerNozzleIn, zInnerNozzleIn))
sketchInnerNozzleIn = elsa.Sketch(pointsInnerNozzleIn)
regionInnerNozzleIn = elsa.ParametricTools.ZRevolvedRegion(sketchInnerNozzleIn)

rOuterNozzleIn = [0.0, 25.0, 25.0, 35.0, 35.0, 0.0]
zOuterNozzleIn = [0.0, 0.0, 20.0, 30.0, 100.0, 100.0]
pointsOuterNozzleIn = list(zip(rOuterNozzleIn, zOuterNozzleIn))
sketchOuterNozzleIn = elsa.Sketch(pointsOuterNozzleIn)
regionOuterNozzleIn = elsa.ParametricTools.ZRevolvedRegion(sketchOuterNozzleIn)

nozzleIn_regions = MTG.AxisRotates([regionInnerNozzleIn, regionOuterNozzleIn], -90.0, axis_vector=(0.0, 1.0, 0.0))
nozzleIn_regions = MTG.Translates(nozzleIn_regions, vector=(+268, 0.0, 597.5))
nozzleIn_regions = MCG.Removes(nozzleIn_regions, limitInlet)
nozzleIn_regions_0 = MTG.AxisRotates(nozzleIn_regions, 0.0)
nozzleIn_regions_120 = MTG.AxisRotates(nozzleIn_regions, 120.0)
nozzleIn_regions_240 = MTG.AxisRotates(nozzleIn_regions, 240.0)

nozzleIn_submodel00 = elsa.OnionSubmodel([water, steel, void], nozzleIn_regions_0)
nozzleIn_universe00 = nozzleIn_submodel00.universe
nozzleIn_region00 = nozzleIn_submodel00.shell_region

nozzleIn_submodel01 = elsa.OnionSubmodel([water, steel, void], nozzleIn_regions_120)
nozzleIn_universe01 = nozzleIn_submodel01.universe
nozzleIn_region01 = nozzleIn_submodel01.shell_region

nozzleIn_submodel02 = elsa.OnionSubmodel([water, steel, void], nozzleIn_regions_240)
nozzleIn_universe02 = nozzleIn_submodel02.universe
nozzleIn_region02 = nozzleIn_submodel02.shell_region

# Outlet Nozzles

limitOutlet = -elsa.openmc.ZCylinder(r=165.0)

rInnerNozzleOut = [0.0, 20.0, 20.0, 25.0, 0.0]
zInnerNozzleOut = [0.0, 0.0, 145.0, 150.0, 150.0]
pointsInnerNozzleOut = list(zip(rInnerNozzleOut, zInnerNozzleOut))
sketchInnerNozzleOut = elsa.Sketch(pointsInnerNozzleOut)
regionInnerNozzleOut = elsa.ParametricTools.ZRevolvedRegion(sketchInnerNozzleOut)

rOuterNozzleOut = [0.0, 25.0, 25.0, 35.0, 35.0, 0.0]
zOuterNozzleOut = [0.0, 0.0, 20.0, 30.0, 150.0, 150.0]
pointsOuterNozzleOut = list(zip(rOuterNozzleOut, zOuterNozzleOut))
sketchOuterNozzleOut = elsa.Sketch(pointsOuterNozzleOut)
regionOuterNozzleOut = elsa.ParametricTools.ZRevolvedRegion(sketchOuterNozzleOut)

nozzleOut_regions = MTG.AxisRotates([regionInnerNozzleOut, regionOuterNozzleOut], +90.0, axis_vector=(0.0, 1.0, 0.0))
nozzleOut_regions = MTG.Translates(nozzleOut_regions, vector=(-268, 0.0, 597.5))
nozzleOut_regions = MCG.Removes(nozzleOut_regions, limitOutlet)
nozzleOut_regions_0 = MTG.AxisRotates(nozzleOut_regions, 0.0)
nozzleOut_regions_120 = MTG.AxisRotates(nozzleOut_regions, 120.0)
nozzleOut_regions_240 = MTG.AxisRotates(nozzleOut_regions, 240.0)

nozzleOut_submodel00 = elsa.OnionSubmodel([water, steel, void], nozzleOut_regions_0)
nozzleOut_universe00 = nozzleOut_submodel00.universe
nozzleOut_region00 = nozzleOut_submodel00.shell_region

nozzleOut_submodel01 = elsa.OnionSubmodel([water, steel, void], nozzleOut_regions_120)
nozzleOut_universe01 = nozzleOut_submodel01.universe
nozzleOut_region01 = nozzleOut_submodel01.shell_region

nozzleOut_submodel02 = elsa.OnionSubmodel([water, steel, void], nozzleOut_regions_240)
nozzleOut_universe02 = nozzleOut_submodel02.universe
nozzleOut_region02 = nozzleOut_submodel02.shell_region

# Combine excore
excore_fills = [nozzleIn_universe00,nozzleIn_universe01,nozzleIn_universe02,nozzleOut_universe00,nozzleOut_universe01,nozzleOut_universe02,]
excore_regions = [nozzleIn_region00, nozzleIn_region01, nozzleIn_region02, nozzleOut_region00, nozzleOut_region01, nozzleOut_region02,]
excore_submodel = elsa.PeasSubmodel(excore_fills, excore_regions, vessel_universe)
excore_universe = excore_submodel.universe

geometry = elsa.GeometryManager.universe_only(excore_universe)

model = elsa.EModel(geometry, materials, None, None, None)
model.export_to_model_xml("models/simple_model/geometries/excore.xml")
