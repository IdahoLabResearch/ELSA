
import numpy as np
import pandas as pds
import openmc
import openmc.model

class TrisoManager:

    def create_centers(radius:float, region:openmc.Region, packing_fraction:float=0.40, path:str = None, cell_id:int=None, **kwargs):
        centers = openmc.model.pack_spheres(radius, region, pf=packing_fraction, **kwargs)
        if path is not None:
            radii = np.full_like(centers[:,0], radius)
            ids = np.full_like(centers[:,0], cell_id)
            df = pds.DataFrame.from_dict({0:centers[:,0], 1:centers[:,1], 2:centers[:,2], 3:radii, 4:ids})
            df.to_csv(path, sep=" ", header=False, index=False)
        return centers

    @staticmethod
    def load_centers(path:str):
        df = pds.read_csv(path, sep=" ", header=None)
        centers = []
        xarray = df[0].to_numpy()
        yarray = df[1].to_numpy()
        zarray = df[2].to_numpy()
        for i in range(len(xarray)):
            centers.append((xarray[i], yarray[i], zarray[i]))
        return centers

    @staticmethod
    def create_lattice(radius:float, universe:openmc.Universe, centers:list, background:openmc.Material | openmc.Universe | openmc.Lattice, region:openmc.Region, pitch:float):
        trisos = [openmc.model.TRISO(radius, universe, center) for center in centers]
        lower_left, upper_right = region.bounding_box
        shape = [int(i+1) for i in (upper_right - lower_left)/pitch]
        triso_lattice = openmc.model.create_triso_lattice(
            trisos=trisos,
            lower_left=lower_left,
            pitch=(pitch, pitch, pitch),
            shape=shape,
            background=background)
        return triso_lattice