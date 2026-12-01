# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
sketch Module

This module defines classes and functions for geometric operations and creating complex regions in OpenMC.
It includes classes for representing points, vectors, curves, polygons, and sketches, and provides methods
for performing various geometric operations such as calculating distances, creating extruded and revolved regions,
and merging polygons.

Classes:
    Point: Represents a point in 2D space.
    Vector: Represents a vector in 2D space.
    Curve: Represents a curved segment between two points with a specified radius.
    Polygon: Represents a polygon defined by a list of points.
    Polygons: Represents a collection of Polygon objects and provides methods for merging and triangulating polygons.
    Sketch: Represents a collection of points and curves, and provides methods for creating extruded and revolved regions.

"""

import openmc
import numpy as np
import shapely
import shapely.ops
import warnings

import matplotlib.figure
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches
import matplotlib.collections


def plot_polygons(polygons: "Polygons"):
    fig = plt.figure(figsize=[6.4, 4.8], dpi=150, frameon=True)
    ax = fig.add_axes([0.16, 0.16, 0.75, 0.75])
    patches = []
    xmin, xmax, ymin, ymax = None, None, None, None
    for polygon in polygons:
        xmin = polygon.bounds[0] if xmin is None else min(xmin, polygon.bounds[0])
        ymin = polygon.bounds[1] if ymin is None else min(ymin, polygon.bounds[1])
        xmax = polygon.bounds[2] if xmax is None else max(xmax, polygon.bounds[2])
        ymax = polygon.bounds[3] if ymax is None else max(ymax, polygon.bounds[3])
        patch = matplotlib.patches.Polygon(np.array(polygon.get_coordinates()))
        patches.append(patch)
    p = matplotlib.collections.PatchCollection(patches)
    colors = np.linspace(0, 100, len(polygons), endpoint=True)
    p.set_array(colors)
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.add_collection(p)
    plt.show()


def round_coeffs(region: openmc.Region):
    if isinstance(region, openmc.Surface):
        for key, value in region.coefficients.items():
            if np.isclose(value, 0.0, rtol=0.0, atol=1.0e-12):
                region.coefficients[key] = 0.0
            else:
                region.coefficients[key] = np.round(value, 12)
    else:
        for surface in region.get_surfaces().values():
            round_coeffs(surface)


class Point:
    """
    Represents a point in 2D space.

    Parameters
    ----------
    x : float
        The x-coordinate of the point.
    y : float
        The y-coordinate of the point.

    Methods
    -------
    equals(other: 'Point') -> bool
        Checks if the point is equal to another point within a tolerance.
    distance_to(other: 'Point') -> float
        Calculates the distance to another point.
    get_barycenter_with(other: 'Point') -> 'Point'
        Calculates the barycenter (midpoint) with another point.
    get_translated_point(vector: 'Vector', norm: float = None) -> 'Point'
        Translates the point by a given vector and norm.
    to_tuple() -> tuple
        Converts the point to a tuple of (x, y).
    to_point_list(tuples: list[tuple]) -> list['Point']
        Converts a list of tuples to a list of Point objects.

    """

    def __init__(self, x: float, y: float):
        """
        Initializes the Point with x and y coordinates.

        Parameters
        ----------
        x : float
            The x-coordinate of the point.
        y : float
            The y-coordinate of the point.

        """
        self.x = x
        self.y = y

    def __str__(self):
        """
        Returns a string representation of the point.

        Returns
        -------
        str
            A string representation of the point in the format "(x, y)".

        """
        return f"({self.x}, {self.y})"

    def equals(self, other: "Point"):
        """
        Checks if the point is equal to another point within a tolerance.

        Parameters
        ----------
        other : Point
            The other point to compare with.

        Returns
        -------
        bool
            True if the points are equal within a tolerance, False otherwise.

        """
        return np.isclose(
            self.to_tuple(), other.to_tuple(), rtol=0.0, atol=1.0e-12
        ).all()

    def distance_to(self, other: "Point"):
        """
        Calculates the distance to another point.

        Parameters
        ----------
        other : Point
            The other point to calculate the distance to.

        Returns
        -------
        float
            The distance to the other point.

        """
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def get_barycenter_with(self, other: "Point"):
        """
        Calculates the barycenter (midpoint) with another point.

        Parameters
        ----------
        other : Point
            The other point to calculate the barycenter with.

        Returns
        -------
        Point
            The barycenter (midpoint) of the two points.

        """
        x = 0.5 * (self.x + other.x)
        y = 0.5 * (self.y + other.y)
        return Point(x, y)

    def get_translated_point(self, vector: "Vector", norm: float = None):
        """
        Translates the point by a given vector and norm.

        Parameters
        ----------
        vector : Vector
            The vector to translate the point by.
        norm : float, optional
            The norm (magnitude) of the translation. If None, uses the norm of the vector. Default is None.

        Returns
        -------
        Point
            The translated point.

        """
        if norm is None:
            norm = vector.get_norm()
        direction = vector.get_unit_vector()
        x = self.x + norm * direction.x
        y = self.y + norm * direction.y
        return Point(x, y)

    def to_tuple(self):
        """
        Converts the point to a tuple of (x, y).

        Returns
        -------
        tuple
            A tuple representation of the point (x, y).

        """
        return (self.x, self.y)

    @staticmethod
    def to_point_list(tuples: list[tuple]) -> list["Point"]:
        """
        Converts a list of tuples to a list of Point objects.

        Parameters
        ----------
        tuples : list of tuple
            A list of tuples, each representing a point (x, y).

        Returns
        -------
        list of Point
            A list of Point objects created from the tuples.

        """
        points = []
        for coord in tuples:
            if isinstance(coord, Point):
                point = coord
            else:
                assert (
                    len(coord) == 2
                ), f"Tuple should only have 2 elements but have {len(coord)}."
                point = Point(x=coord[0], y=coord[1])
            points.append(point)
        return points


class Vector:
    """
    Represents a vector in 2D space.

    Parameters
    ----------
    x : float
        The x-component of the vector.
    y : float
        The y-component of the vector.

    Methods
    -------
    get_norm() -> float
        Calculates the norm (magnitude) of the vector.
    get_unit_vector() -> 'Vector'
        Calculates the unit vector (normalized vector).
    get_rotated_vector(angle_in_deg: float) -> 'Vector'
        Rotates the vector by a given angle in degrees.
    get_vertical_plane(origin: Point) -> openmc.Plane
        Creates a vertical plane defined by the vector and an origin point.
    get_conic_region(origin: Point) -> openmc.Region
        Creates a conic region defined by the vector and an origin point.
    scalar_product(other: 'Vector') -> float
        Calculates the scalar (dot) product with another vector.
    cross_product(other: 'Vector') -> float
        Calculates the cross product with another vector.
    to_tuple() -> tuple
        Converts the vector to a tuple of (x, y).
    from_two_points(cls, origin: Point, tip: Point) -> 'Vector'
        Creates a vector from two points.

    """

    def __init__(self, x: float, y: float):
        """
        Initializes the Vector with x and y components.

        Parameters
        ----------
        x : float
            The x-component of the vector.
        y : float
            The y-component of the vector.

        """
        self.x = x
        self.y = y

    def __str__(self):
        """
        Returns a string representation of the vector.

        Returns
        -------
        str
            A string representation of the vector in the format "(x, y)".

        """
        return f"({self.x}, {self.y})"

    def get_norm(self):
        """
        Calculates the norm (magnitude) of the vector.

        Returns
        -------
        float
            The norm (magnitude) of the vector.

        """
        return (self.x**2 + self.y**2) ** 0.5

    def get_unit_vector(self):
        """
        Calculates the unit vector (normalized vector).

        Returns
        -------
        Vector
            The unit vector (normalized vector).

        """
        norm = self.get_norm()
        x = self.x / norm
        y = self.y / norm
        return Vector(x, y)

    def get_rotated_vector(self, angle_in_deg: float):
        """
        Rotates the vector counterclockwise by a given angle in degrees.

        Parameters
        ----------
        angle_in_deg : float
            The angle by which to rotate the vector, in degrees.

        Returns
        -------
        Vector
            The rotated vector.

        """
        angleInRad = np.radians(angle_in_deg)
        x = self.x * np.cos(angleInRad) - self.y * np.sin(angleInRad)
        y = self.x * np.sin(angleInRad) + self.y * np.cos(angleInRad)
        return Vector(x, y)

    def get_vertical_plane(self, origin: Point):
        """
        Creates a vertical plane defined by the vector and an origin point.

        Parameters
        ----------
        origin : Point
            The origin point through which the plane passes.

        Returns
        -------
        openmc.Plane
            The vertical plane defined by the vector and the origin point.

        """
        unit = self.get_unit_vector()
        a = unit.x
        b = unit.y
        c = 0.0
        d = a * origin.x + b * origin.y
        plane = openmc.Plane(a=a, b=b, c=c, d=d)
        return plane

    def get_conic_region(self, origin: Point):
        """
        Creates a conic region defined by the vector and an origin point.

        Parameters
        ----------
        origin : Point
            The origin point defining the conic region.

        Returns
        -------
        openmc.Region
            The conic region defined by the vector and the origin point.

        """
        if np.isclose(
            self.scalar_product(Vector(1.0, 0.0)), 0.0, rtol=0.0, atol=1.0e-12
        ):
            plane = openmc.ZPlane(z0=origin.y)
            if self.scalar_product(Vector(0.0, 1.0)) > 0.0:
                return -plane
            else:
                return +plane
        elif np.isclose(
            self.scalar_product(Vector(0.0, 1.0)), 0.0, rtol=0.0, atol=1.0e-12
        ):
            cylinder = openmc.ZCylinder(x0=0.0, y0=0.0, r=origin.x)
            if self.scalar_product(Vector(1.0, 0.0)) > 0.0:
                return -cylinder
            else:
                return +cylinder
        else:
            unit = self.get_unit_vector()
            z0 = origin.y + origin.x * unit.x / unit.y
            r2 = (unit.y / unit.x) ** 2
            conic = openmc.ZCone(x0=0.0, y0=0.0, z0=z0, r2=r2)
            plane = openmc.ZPlane(z0)
            if origin.y - z0 > 0.0:
                region = +plane
            else:
                region = -plane
            if self.scalar_product(Vector(1.0, 0.0)) > 0.0:
                region = region & -conic
            else:
                region = ~(region & -conic)
            return region

    def scalar_product(self, other: "Vector"):
        """
        Calculates the scalar (dot) product with another vector.

        Parameters
        ----------
        other : Vector
            The other vector to calculate the scalar product with.

        Returns
        -------
        float
            The scalar product of the two vectors.

        """
        return self.x * other.x + self.y * other.y

    def cross_product(self, other: "Vector"):
        """
        Calculates the cross product with another vector.

        Parameters
        ----------
        other : Vector
            The other vector to calculate the cross product with.

        Returns
        -------
        float
            The cross product of the two vectors.

        """
        return self.x * other.y - self.y * other.x

    def to_tuple(self):
        """
        Converts the vector to a tuple of (x, y).

        Returns
        -------
        tuple
            A tuple representation of the vector (x, y).

        """
        return (self.x, self.y)

    @classmethod
    def from_two_points(cls, origin: Point, tip: Point):
        """
        Creates a vector from two points.

        Parameters
        ----------
        origin : Point
            The origin point of the vector.
        tip : Point
            The tip point of the vector.

        Returns
        -------
        Vector
            The vector created from the two points.

        """
        x = tip.x - origin.x
        y = tip.y - origin.y
        return cls(x, y)


class Curve:
    """
    Represents a curved segment between two points with a specified radius.

    Parameters
    ----------
    pt0 : Point
        The starting point of the curve.
    pt1 : Point
        The ending point of the curve.
    r : float
        The radius of the curve.
    clockwise : bool, optional
        If True, the curve is drawn clockwise. Default is True.
    center_side : str, optional
        Indicates which side of the curve the center lies on ('LEFT' or 'RIGHT'). Default is 'RIGHT'.

    Methods
    -------
    _get_extruded_region() -> openmc.Halfspace
        Creates an extruded region defined by the curve.
    _get_revolved_region() -> openmc.Halfspace
        Creates a revolved region defined by the curve.
    from_radius(cls, pt0: Point, pt1: Point, r: float, clockwise=True, center_side='RIGHT') -> 'Curve'
        Creates a curve from two points and a radius.
    from_third_point(cls, pt0: tuple | Point, pt1: tuple | Point, pt2: tuple | Point, clockwise=True) -> 'Curve'
        Creates a curve from two points and a third point.
    from_tangent(cls, pt0: Point, pt1: Point, tangent_to: Point, tangent_direction: Vector, clockwise=True) -> 'Curve'
        Creates a curve that is tangent to a specified point and direction.

    """

    def __init__(
        self,
        pt0: Point,
        pt1: Point,
        r: float,
        clockwise=True,
        center_side="RIGHT",
        force_sphere=False,
    ):
        """
        Initializes the Curve with the specified points, radius, direction, and center side.

        Parameters
        ----------
        pt0 : Point
            The starting point of the curve.
        pt1 : Point
            The ending point of the curve.
        r : float
            The radius of the curve.
        clockwise : bool, optional
            If True, the curve is drawn clockwise. Default is True.
        center_side : str, optional
            Indicates which side of the curve the center lies on ('LEFT' or 'RIGHT'). Default is 'RIGHT'.

        """
        self.pt0 = pt0 if isinstance(pt0, Point) else Point(*pt0)
        self.pt1 = pt1 if isinstance(pt1, Point) else Point(*pt1)
        self.r = r
        self.clockwise = clockwise
        assert center_side in ["LEFT", "RIGHT"]
        self.center_side = center_side
        self.force_sphere = force_sphere

    def __str__(self):
        """
        Returns a string representation of the curve.

        Returns
        -------
        str
            A string representation of the curve in the format "pt0 - pt1 RADIUS: r".

        """
        return f"{self.pt0} - {self.pt1} RADIUS: {self.r}"

    def _get_extruded_region(self) -> openmc.Halfspace:
        """
        Creates an extruded region defined by the curve.

        Returns
        -------
        openmc.Halfspace
            The extruded region defined by the curve.

        """
        pt0, pt1, r = self.pt0, self.pt1, self.r
        vector = Vector.from_two_points(pt0, pt1)
        norm = vector.get_norm()
        direction = vector.get_rotated_vector(90.0).get_unit_vector()
        middle = pt0.get_barycenter_with(pt1)
        rmin = 0.5 * norm
        assert (
            r >= rmin
        ), f"Points are too far away, radius is {r} but should be at least {rmin}"
        rd = (r**2 - rmin**2) ** 0.5
        if self.center_side == "LEFT":
            circle_center = middle.get_translated_point(direction, +rd)
        else:
            circle_center = middle.get_translated_point(direction, -rd)
        x0, y0 = circle_center.to_tuple()
        plane = direction.get_vertical_plane(middle)
        round_coeffs(plane)
        cylinder = openmc.ZCylinder(x0, y0, r)
        round_coeffs(cylinder)
        if self.clockwise:
            return +plane & -cylinder
        else:
            return -plane & -cylinder

    def _get_revolved_region(self) -> openmc.Halfspace:
        """
        Creates a revolved region defined by the curve.

        Returns
        -------
        openmc.Halfspace
            The revolved region defined by the curve.

        """
        pt0, pt1, r = self.pt0, self.pt1, self.r
        vector = Vector.from_two_points(pt0, pt1)
        norm = vector.get_norm()
        direction = vector.get_rotated_vector(90.0).get_unit_vector()
        middle = pt0.get_barycenter_with(pt1)
        rmin = 0.5 * norm
        assert (
            r >= rmin
        ), f"Points are too far away, radius is {r} but should be at least {rmin}"
        rd = (r**2 - rmin**2) ** 0.5
        if self.center_side == "LEFT":
            circle_center = middle.get_translated_point(direction, +rd)
        else:
            circle_center = middle.get_translated_point(direction, -rd)
        x0, y0 = circle_center.to_tuple()
        plane = direction.get_conic_region(middle)
        round_coeffs(plane)
        if np.isclose(x0, 0.0, rtol=0.0, atol=1.0e-12) or self.force_sphere:
            revolvedCircle = -openmc.Sphere(x0=0.0, y0=0.0, z0=y0, r=r)
        else:
            revolvedCircle = -openmc.ZTorus(x0=0.0, y0=0.0, z0=y0, a=x0, b=r, c=r)
        round_coeffs(revolvedCircle)
        if self.clockwise:
            return ~plane & revolvedCircle
        else:
            return plane & revolvedCircle

    @classmethod
    def from_radius(
        cls,
        pt0: Point,
        pt1: Point,
        r: float,
        clockwise=True,
        center_side="RIGHT",
        force_sphere=False,
    ):
        """
        Creates a curve from two points and a radius.

        Parameters
        ----------
        pt0 : Point
            The starting point of the curve.
        pt1 : Point
            The ending point of the curve.
        r : float
            The radius of the curve.
        clockwise : bool, optional
            If True, the curve is drawn clockwise. Default is True.
        center_side : str, optional
            Indicates which side of the curve the center lies on ('LEFT' or 'RIGHT'). Default is 'RIGHT'.

        Returns
        -------
        Curve
            The created curve.

        """
        return cls(pt0, pt1, r, clockwise, center_side, force_sphere)

    @classmethod
    def from_third_point(
        cls,
        pt0: tuple | Point,
        pt1: tuple | Point,
        pt2: tuple | Point,
        clockwise=True,
        force_sphere=False,
    ):
        """
        Creates a curve from two points and a third point.

        Parameters
        ----------
        pt0 : tuple or Point
            The starting point of the curve.
        pt1 : tuple or Point
            The ending point of the curve.
        pt2 : tuple or Point
            A third point defining the curve.
        clockwise : bool, optional
            If True, the curve is drawn clockwise. Default is True.

        Returns
        -------
        Curve
            The created curve.

        """
        pt0 = Point(pt0[0], pt0[1]) if isinstance(pt0, tuple) else pt0
        pt1 = Point(pt1[0], pt1[1]) if isinstance(pt1, tuple) else pt1
        pt2 = Point(pt2[0], pt2[1]) if isinstance(pt2, tuple) else pt2
        x0, y0 = pt0.x, pt0.y
        x1, y1 = pt1.x, pt1.y
        x2, y2 = pt2.x, pt2.y
        a = pt1.distance_to(pt0)
        b = pt2.distance_to(pt1)
        c = pt0.distance_to(pt2)
        area = abs(x0 * (y1 - y2) + x1 * (y2 - y0) + x2 * (y0 - y1))
        assert area > 0.0, f"Points are aligned. Radius would be infinite."
        r = a * b * c / (2 * area)
        # center side
        vector = Vector.from_two_points(pt0, pt1)
        direction = vector.get_rotated_vector(90.0).get_unit_vector()
        rmin = 0.5 * vector.get_norm()
        rd = (r**2 - rmin**2) ** 0.5
        middle = pt0.get_barycenter_with(pt1)
        circle_left = middle.get_translated_point(direction, +rd)
        circle_right = middle.get_translated_point(direction, -rd)
        if abs(circle_left.distance_to(pt2) - r) <= abs(
            circle_right.distance_to(pt2) - r
        ):
            center_side = "LEFT"
        else:
            center_side = "RIGHT"
        return cls(pt0, pt1, r, clockwise, center_side, force_sphere)

    @classmethod
    def from_tangent(
        cls,
        pt0: Point,
        pt1: Point,
        tangent_to: Point,
        tangent_direction: Vector,
        clockwise=True,
        force_sphere=False,
    ):
        """
        Creates a curve that is tangent to a specified point and direction.

        Parameters
        ----------
        pt0 : Point
            The starting point of the curve.
        pt1 : Point
            The ending point of the curve.
        tangent_to : Point
            The point at which the curve is tangent.
        tangent_direction : Vector
            The direction of the tangent at the tangent point.
        clockwise : bool, optional
            If True, the curve is drawn clockwise. Default is True.

        Returns
        -------
        Curve
            The created curve.

        """
        pt0 = Point(pt0[0], pt0[1]) if isinstance(pt0, tuple) else pt0
        pt1 = Point(pt1[0], pt1[1]) if isinstance(pt1, tuple) else pt1
        tangent_to = (
            Point(tangent_to[0], tangent_to[1])
            if isinstance(tangent_to, tuple)
            else tangent_to
        )
        tangent_direction = (
            Vector(tangent_direction[0], tangent_direction[1])
            if isinstance(tangent_direction, tuple)
            else tangent_direction
        )
        assert tangent_to.equals(pt0) or tangent_to.equals(
            pt1
        ), f"Point of tangent should be {pt0} or {pt1}."
        if tangent_to.equals(pt0):
            pointsVector = Vector.from_two_points(pt0, pt1)
        else:
            pointsVector = Vector.from_two_points(pt1, pt0)
        normDir = tangent_direction.get_norm()
        distance = pointsVector.get_norm()
        sina = abs(tangent_direction.cross_product(pointsVector)) / (normDir * distance)
        assert sina > 0.0, f"Second point on tangent. Radius would be infinite."
        rmin = distance / 2
        r = rmin / sina
        # center side
        vector = Vector.from_two_points(pt0, pt1)
        direction = vector.get_rotated_vector(90.0).get_unit_vector()
        rmin = 0.5 * vector.get_norm()
        rd = (r**2 - rmin**2) ** 0.5
        middle = pt0.get_barycenter_with(pt1)
        circle_left = middle.get_translated_point(direction, +rd)
        circle_right = middle.get_translated_point(direction, -rd)
        leftVector = Vector.from_two_points(circle_left, tangent_to)
        rightVector = Vector.from_two_points(circle_right, tangent_to)
        if abs(tangent_direction.scalar_product(leftVector)) <= abs(
            tangent_direction.scalar_product(rightVector)
        ):
            center_side = "LEFT"
        else:
            center_side = "RIGHT"
        return cls(pt0, pt1, r, clockwise, center_side, force_sphere)


class Polygon(list[Point]):
    """
    Represents a polygon defined by a list of points.

    Parameters
    ----------
    points : list of Point
        A list of points defining the vertices of the polygon.

    Methods
    -------
    to_shapely() -> shapely.geometry.Polygon
        Converts the polygon to a Shapely Polygon object.
    equals(polygon: 'Polygon') -> bool
        Checks if the polygon is equal to another polygon.
    is_convex() -> bool
        Checks if the polygon is convex.
    get_coordinates() -> list of tuple
        Returns the coordinates of the polygon as a list of tuples.
    get_shared_path(polygon: 'Polygon') -> list of tuple
        Returns the shared path (coordinates) with another polygon.
    merge_with(polygon: 'Polygon') -> 'Polygon'
        Merges the polygon with another polygon.
    triangulation() -> 'Polygons'
        Performs Delaunay triangulation on the polygon and returns the resulting triangles.
    get_convex_extrusion() -> openmc.Halfspace
        Creates an extruded region defined by the convex hull of the polygon.
    get_convex_revolution() -> openmc.Halfspace
        Creates a revolved region defined by the convex hull of the polygon.
    from_shapely(cls, shapely_polygon: shapely.geometry.Polygon) -> 'Polygon'
        Creates a Polygon object from a Shapely Polygon object.

    """

    def __init__(self, points):
        """
        Initializes the Polygon with a list of points.

        Parameters
        ----------
        points : list of Point
            A list of points defining the vertices of the polygon.

        """
        points = Point.to_point_list(points)
        assert len(points) >= 3, f"At least 3 points are needed to define a Polygon."
        shLine = shapely.LinearRing(
            [points[i].to_tuple() for i in range(0, len(points))]
        )
        if shapely.is_ccw(shLine):
            points = Point.to_point_list(
                [points[-1 - i] for i in range(0, len(points))]
            )
        super().__init__(points)
        coordinates = np.array(self.get_coordinates())
        self.bounds = (
            np.min(coordinates[:, 0]),
            np.min(coordinates[:, 1]),
            np.max(coordinates[:, 0]),
            np.max(coordinates[:, 1]),
        )

    def __str__(self):
        """
        Returns a string representation of the polygon.

        Returns
        -------
        str
            A string representation of the polygon, including the number of points and their coordinates.

        """
        strout = f"Polygon with {len(self)} points:"
        for i, point in enumerate(self):
            strout += f" {point}"
        return strout

    def to_shapely(self):
        """
        Converts the polygon to a Shapely Polygon object.

        Returns
        -------
        shapely.geometry.Polygon
            A Shapely Polygon object representing the polygon.

        """
        shell = self.get_coordinates()
        polygon = shapely.Polygon(shell, holes=None)
        return polygon

    def equals(self, polygon: "Polygon"):
        """
        Checks if the polygon is equal to another polygon.

        Parameters
        ----------
        polygon : Polygon
            The other polygon to compare with.

        Returns
        -------
        bool
            True if the polygons are equal, False otherwise.

        """
        shPolygon = self.to_shapely()
        shOtherPolygon = polygon.to_shapely()
        return shPolygon.equals(shOtherPolygon)

    def is_convex(self):
        """
        Checks if the polygon is convex.

        Returns
        -------
        bool
            True if the polygon is convex, False otherwise.

        """
        shPolygon = self.to_shapely()
        return shPolygon.equals(shPolygon.convex_hull)

    def get_coordinates(self):
        """
        Returns the coordinates of the polygon as a list of tuples.

        Returns
        -------
        list of tuple
            A list of tuples representing the coordinates of the polygon.

        """
        coords = [point.to_tuple() for point in self]
        return coords

    def get_shared_path(self, polygon: "Polygon"):
        """
        Returns the shared path (coordinates) with another polygon.

        Parameters
        ----------
        polygon : Polygon
            The other polygon to find the shared path with.

        Returns
        -------
        list of tuple
            A list of tuples representing the shared path coordinates.

        """
        shPolygon = self.to_shapely()
        otherShPolygon = polygon.to_shapely()
        shared_path = (
            shapely.ops.shared_paths(shPolygon.exterior, otherShPolygon.exterior)
            .geoms[1]
            .geoms
        )
        shared_path_coords = []
        if len(shared_path) == 1:
            shared_path_coords = list(shared_path[0].coords)
        return shared_path_coords

    def merge_with(self, polygon: "Polygon"):
        """
        Merges the polygon with another polygon.

        Parameters
        ----------
        polygon : Polygon
            The other polygon to merge with.

        Returns
        -------
        Polygon
            The merged polygon.

        """
        selfCoords = self.get_coordinates()
        otherCoords = polygon.get_coordinates()
        for pt in selfCoords:
            if pt not in otherCoords:
                i1 = selfCoords.index(pt)
                break
        newcoords = []
        for i in range(0, len(selfCoords)):
            ipt1 = (i + i1) % len(selfCoords)
            pt = selfCoords[ipt1]
            newcoords.append(pt)
            if pt in otherCoords:
                i2 = otherCoords.index(pt) + 1
                break
        for i in range(0, len(otherCoords)):
            ipt2 = (i + i2) % len(otherCoords)
            pt = otherCoords[ipt2]
            newcoords.append(pt)
            if pt in selfCoords:
                i1 = selfCoords.index(pt) + 1
                break
        for i in range(0, len(selfCoords)):
            ipt1 = (i + i1) % len(selfCoords)
            pt = selfCoords[ipt1]
            if pt is newcoords[0]:
                break
            else:
                newcoords.append(pt)
        return Polygon(newcoords)

    def triangulation(self):

        def _is_flat_triangle(triangle_points):
            p1, p2, p3 = [Point(*p) for p in triangle_points]
            v1 = Vector.from_two_points(p2, p1)
            v2 = Vector.from_two_points(p3, p1)
            cross_product = v2.cross_product(v1)
            return np.isclose(cross_product, 0.0, rtol=0.0, atol=1.0e-12)

        if len(self.get_coordinates()) < 3:
            raise ValueError("Polygon should have at least 3 points.")
        if len(self.get_coordinates()) == 3:
            return Polygons([self])
        else:
            coordinates = self.get_coordinates()
            shPolygon = self.to_shapely()
            for i in range(2, len(coordinates)):
                polyCoord = [
                    coordinates[c]
                    for c in range(0, len(coordinates))
                    if c not in [i - 1]
                ]
                triCoord = [coordinates[c] for c in [i, i - 1, i - 2]]
                newShPolygon = shapely.Polygon(polyCoord, holes=None)
                newShTriangle = shapely.Polygon(triCoord, holes=None)
                if (
                    shPolygon.contains(newShPolygon)
                    and shPolygon.contains(newShTriangle)
                    and not _is_flat_triangle(triCoord)
                ):
                    triangle = Polygon.from_shapely(newShTriangle)
                    subTriangles = Polygon.from_shapely(newShPolygon).triangulation()
                    return Polygons([triangle, *subTriangles])
            else:
                raise ValueError(f"Could not slice polygon into triangle: {self}")

    def get_convex_extrusion(self):
        """
        Creates an extruded region defined by the convex hull of the polygon.

        Returns
        -------
        openmc.Halfspace
            The extruded region defined by the convex hull of the polygon.

        """
        coords = self.get_coordinates()
        region = None
        for i in range(0, len(coords)):
            pt0 = Point(*coords[i - 1])
            pt1 = Point(*coords[i])
            vector = Vector.from_two_points(pt0, pt1)
            direction = vector.get_rotated_vector(+90.0)
            plane = direction.get_vertical_plane(pt0)
            region = -plane if region is None else -plane & region
        round_coeffs(region)
        return region

    def get_convex_revolution(self):
        """
        Creates a revolved region defined by the convex hull of the polygon.

        Returns
        -------
        openmc.Halfspace
            The revolved region defined by the convex hull of the polygon.

        """
        assert np.all([point.x >= 0.0 for point in self]), f"Radius should be positive."
        coords = self.get_coordinates()
        region = None
        for i in range(0, len(coords)):
            pt0 = Point(*coords[i - 1])
            pt1 = Point(*coords[i])
            if pt0.x > 0.0 or pt1.x > 0.0:
                vector = Vector.from_two_points(pt0, pt1)
                middle = pt0.get_barycenter_with(pt1)
                direction = vector.get_rotated_vector(+90.0)
                conic = direction.get_conic_region(middle)
                region = conic if region is None else conic & region
        round_coeffs(region)
        return region

    @classmethod
    def from_shapely(cls, shapely_polygon: shapely.Polygon):
        """
        Creates a Polygon object from a Shapely Polygon object.

        Parameters
        ----------
        shapely_polygon : shapely.geometry.Polygon
            A Shapely Polygon object.

        Returns
        -------
        Polygon
            A Polygon object created from the Shapely Polygon object.

        """
        coordinates = list(shapely_polygon.exterior.coords)[:-1]
        return cls(coordinates)


class Polygons(list[Polygon]):
    """
    Represents a collection of Polygon objects and provides methods for merging and triangulating polygons.

    Parameters
    ----------
    polygons : list of Polygon, optional
        A list of Polygon objects to initialize the collection. Default is an empty list.

    Methods
    -------
    get_network() -> dict[int, list[int]]
        Creates a network of neighboring polygons.
    get_neighbors(index: int) -> list[int]
        Finds the neighboring polygons for a given polygon index.
    merge_into_convexs() -> list[Polygon]
        Merges the polygons into convex polygons.

    """

    def __init__(self, polygons=[]):
        """
        Initializes the Polygons collection with a list of Polygon objects.

        Parameters
        ----------
        polygons : list of Polygon, optional
            A list of Polygon objects to initialize the collection. Default is an empty list.

        """
        super().__init__()
        for polygon in polygons:
            assert isinstance(polygon, Polygon)
            self.append(polygon)

    def get_network(self) -> dict[int, list[int]]:
        """
        Creates a network of neighboring polygons.

        Returns
        -------
        dict of int to list of int
            A dictionary where the keys are polygon indices and the values are lists of neighboring polygon indices.

        """
        network = {}
        for i in range(0, len(self)):
            network[i] = self.get_neighbors(i)
        return network

    def get_neighbors(self, index: int) -> list:
        """
        Finds the neighboring polygons for a given polygon index.

        Parameters
        ----------
        index : int
            The index of the polygon for which to find neighbors.

        Returns
        -------
        list of int
            A list of indices of neighboring polygons.

        """
        thisPolygon = self[index]
        neighbors = []
        for i, polygon in enumerate(self):
            if not thisPolygon.equals(polygon):
                shared_path = thisPolygon.get_shared_path(polygon)
                if len(shared_path) > 1:
                    neighbors.append(i)
        return neighbors

    def merge_into_convexs(self) -> "Polygons":
        """
        Merges the polygons into convex polygons.

        Returns
        -------
        list of Polygon
            A list of convex polygons resulting from merging the original polygons.

        """
        if len(self) == 0:
            return []
        elif len(self) == 1:
            return self
        elif len(self) == 2:
            polygon1 = self[0]
            polygon2 = self[1]
            merged = polygon1.merge_with(polygon2)
            if merged.is_convex():
                return [merged]
            else:
                return self
        else:
            network = self.get_network()
            tail = None
            for node, node_list in network.items():
                if len(node_list) == 1:
                    tail = node
                    break
            index1: int = tail
            index2: int = network[tail][0]
            polygon1 = self[index1]
            polygon2 = self[index2]
            merged = polygon1.merge_with(polygon2)
            if merged.is_convex():
                polygons_to_merge = [merged] + [
                    self[i] for i in range(0, len(self)) if i not in [index1, index2]
                ]
                merged_polygons = Polygons(polygons_to_merge).merge_into_convexs()
                return merged_polygons
            else:
                polygons_to_merge = [
                    self[i] for i in range(0, len(self)) if i not in [index1]
                ]
                merged_polygons = Polygons(polygons_to_merge).merge_into_convexs()
                return Polygons([polygon1] + merged_polygons)


class Sketch:
    """
    Represents a collection of points and curves, and provides methods for creating extruded and revolved regions.

    Parameters
    ----------
    points : list of Point, optional
        A list of points to initialize the sketch. Default is an empty list.
    """

    def __init__(self, points: list[Point] = []):
        self.points: list[Point] = Point.to_point_list(points)
        self.curves: list[Curve] = []

    def __str__(self):
        strout = "POINTS:\n"
        for point in self.points:
            strout += point.__str__() + "\n"
        strout += "\nCURVES:\n"
        for curve in self.curves:
            strout += curve.__str__() + "\n"
        return strout

    def add_point(self, x0, y0, insert_at: int = None):
        """
        Adds a point to the sketch at the specified coordinates.

        Parameters
        ----------
        x0 : float
            The x-coordinate of the point.
        y0 : float
            The y-coordinate of the point.
        insert_at : int, optional
            The index at which to insert the point. If None, the point is appended to the end. Default is None.

        Returns
        -------
        Point
            The added point.

        """
        pt = Point(x0, y0)
        if insert_at is None:
            insert_at = len(self.points)
        for curve in self.curves:
            substitued_pt = self.points[insert_at % len(self.points)]
            if substitued_pt.equals(curve.pt0) or substitued_pt.equals(curve.pt1):
                warnings.warn(
                    f"Point insertion conflicts with curve defined between points '{curve.pt0}' and '{curve.pt1}'"
                )
        self.points.insert(insert_at, pt)
        return pt

    def add_curve(
        self,
        pt0: int | Point | tuple,
        pt1: int | Point | tuple,
        r: float = None,
        pt2: int | Point | tuple = None,
        tangent_to: int | Point | tuple = None,
        tangent_direction: int | Vector | tuple = None,
        center_side="IN",
        operation="ADD",
        force_sphere=False,
    ):
        """
        Adds a curve to the sketch.

        Parameters
        ----------
        pt0 : int or Point or tuple
            The starting point of the curve.
        pt1 : int or Point or tuple
            The ending point of the curve.
        r : float, optional
            The radius of the curve. Default is None.
        pt2 : int or Point or tuple, optional
            A third point defining the curve. Default is None.
        tangent_to : int or Point or tuple, optional
            The point at which the curve is tangent. Default is None.
        tangent_direction : int or Vector or tuple, optional
            The direction of the tangent at the tangent point. Default is None.
        center_side : str, optional
            Indicates which side of the curve the center lies on ('IN' or 'OUT'). Default is 'IN'.
        operation : str, optional
            Indicates whether to add or subtract the curve from the sketch ('ADD' or 'SUBSTRACT'). Default is 'ADD'.

        Returns
        -------
        Curve
            The added curve.

        Raises
        ------
        TypeError
            If pt0 or pt1 is not a tuple, Point, or int.
        ValueError
            If neither r, pt2, nor tangent_direction are provided.

        """
        assert operation in ["ADD", "SUBSTRACT"]
        assert center_side in ["IN", "OUT"]
        polygon = self._get_polygon()
        polygon_coords = polygon.get_coordinates()
        input_index_coords = [p.to_tuple() for p in self.points]
        if isinstance(pt0, int):
            ipt0 = pt0
            pt0 = input_index_coords[ipt0]
        elif isinstance(pt0, Point):
            assert (
                pt0.to_tuple() in polygon_coords
            ), f"Point {pt0} is not in the sketch."
            ipt0 = polygon_coords.index(pt0.to_tuple())
        elif isinstance(pt0, tuple):
            x, y = pt0
            pt0 = Point(x, y)
            assert (
                pt0.to_tuple() in polygon_coords
            ), f"Point {pt0} is not in the sketch."
            ipt0 = polygon_coords.index(pt0.to_tuple())
        else:
            raise TypeError(f"pt0 should be tuple, Point or int but is: '{type(pt0)}'.")
        if isinstance(pt1, int):
            ipt1 = pt1
            pt1 = input_index_coords[ipt1]
        elif isinstance(pt1, Point):
            assert (
                pt1.to_tuple() in polygon_coords
            ), f"Point {pt1} is not in the sketch."
            ipt1 = polygon_coords.index(pt1.to_tuple())
        elif isinstance(pt1, tuple):
            x, y = pt1
            pt1 = Point(x, y)
            assert (
                pt1.to_tuple() in polygon_coords
            ), f"Point {pt1} is not in the sketch."
            ipt1 = polygon_coords.index(pt1.to_tuple())
        else:
            raise TypeError(f"pt1 should be tuple, Point or int but is: '{type(pt1)}'.")
        ipt0, ipt1, pt0, pt1 = self._order_points(ipt0, ipt1, pt0, pt1)
        clockwise = True if operation == "ADD" else False
        curve_center = "RIGHT" if center_side == "IN" else "LEFT"
        if r is not None:
            curve = Curve.from_radius(
                pt0, pt1, r, clockwise, curve_center, force_sphere
            )
            self.curves.append(curve)
        elif pt2 is not None:
            curve = Curve.from_third_point(pt0, pt1, pt2, clockwise, force_sphere)
            self.curves.append(curve)
        elif tangent_to is not None and tangent_direction is not None:
            if isinstance(tangent_to, int):
                tangent_to = input_index_coords[tangent_to]
            curve = Curve.from_tangent(
                pt0, pt1, tangent_to, tangent_direction, clockwise, force_sphere
            )
            self.curves.append(curve)
        else:
            raise ValueError(
                "Should provide either a radius, a point or a tangent vector."
            )
        return curve

    def _get_polygon(self) -> Polygon:
        """
        Returns the polygon formed by the points in the sketch.

        Returns
        -------
        Polygon
            The polygon formed by the points in the sketch.

        """
        tuple_points = [pt.to_tuple() for pt in self.points]
        polygon = Polygon(tuple_points)
        return polygon

    def __split_in_convexs(self) -> Polygons:
        """
        Splits the polygon into convex polygons using Delaunay triangulation.

        Returns
        -------
        Polygons
            A collection of convex polygons resulting from the split.

        """
        polygon = self._get_polygon()
        triangles = polygon.triangulation()
        # plot_polygons(triangles)
        return triangles.merge_into_convexs()

    def _get_extruded_region(self) -> openmc.Halfspace:
        """
        Creates an extruded region defined by the sketch.

        Returns
        -------
        openmc.Halfspace
            The extruded region defined by the sketch.

        """
        convexs = self.__split_in_convexs()
        extruded_region = None
        for convex in convexs:
            region = convex.get_convex_extrusion()
            if extruded_region is None:
                extruded_region = region
            else:
                extruded_region = region | extruded_region
        for curve in self.curves:
            region = curve._get_extruded_region()
            if curve.clockwise:
                extruded_region = extruded_region | region
        for curve in self.curves:
            region = curve._get_extruded_region()
            if not curve.clockwise:
                extruded_region = extruded_region & ~region
        return extruded_region

    def _get_revolved_region(self) -> openmc.Halfspace:
        """
        Creates a revolved region defined by the sketch.

        Returns
        -------
        openmc.Halfspace
            The revolved region defined by the sketch.

        """
        convexs = self.__split_in_convexs()
        # plot_polygons(convexs)
        extruded_region = None
        for convex in convexs:
            region = convex.get_convex_revolution()
            if extruded_region is None:
                extruded_region = region
            else:
                extruded_region = region | extruded_region
        for curve in self.curves:
            region = curve._get_revolved_region()
            if curve.clockwise:
                extruded_region = extruded_region | region
        for curve in self.curves:
            region = curve._get_revolved_region()
            if not curve.clockwise:
                extruded_region = extruded_region & ~region
        return extruded_region

    def _order_points(self, ipt0: int, ipt1: int, pt0: float, pt1: float):
        """
        Orders two points and their indices to ensure they are in the correct sequence.

        Parameters
        ----------
        ipt0 : int
            The index of the first point.
        ipt1 : int
            The index of the second point.
        pt0 : Point
            The first point.
        pt1 : Point
            The second point.

        Returns
        -------
        tuple of (int, int, Point, Point)
            A tuple containing the ordered indices and points in the format (ipt0, ipt1, pt0, pt1).

        """
        if ipt1 - ipt0 == 1:
            return ipt0, ipt1, pt0, pt1
        elif ipt0 - ipt1 == 1:
            return ipt1, ipt0, pt1, pt0
        elif ipt0 == len(self.points) - 1 and ipt1 == 0:
            return ipt0, ipt1, pt0, pt1
        elif ipt1 == len(self.points) - 1 and ipt0 == 0:
            return ipt1, ipt0, pt1, pt0
        else:
            raise ValueError(
                f"Points should follow each other in the list, but are of index {ipt0} and {ipt1}."
            )
