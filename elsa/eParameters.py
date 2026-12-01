# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utility classes for handling ELSA parameters.

This module provides two container classes:

* :class:`EParameter` - a single named parameter that can store scalar,
  boolean, string, or NumPy-compatible array values and can be serialized to
  and from an XML representation.
* :class:`EParameters` - a mutable collection of :class:`EParameter` objects
  with convenience methods for lookup, XML export, and import.

Both classes rely on OpenMC's ``checkvalue`` utilities to validate input
types and on the ``openmc._xml`` helper for pretty-printing XML output.
"""

import numpy as np
from typing import Optional
from pathlib import Path
import xml.etree.ElementTree as ET
from openmc._xml import clean_indentation
from openmc.mixin import IDManagerMixin
from openmc.checkvalue import PathLike
import openmc.checkvalue as cv
import warnings


class EParameter(IDManagerMixin):
    """
    Single ELSA parameter.

    An :class:`EParameter` stores a name/value pair that can be written to an
    OpenMC ``parameters.xml`` file.  The value may be a scalar (``int``,
    ``float``, ``bool`` or ``str``) or any array-like object that can be cast
    to a NumPy ``float`` array.

    Attributes
    ----------
    id : int
        Unique identifier assigned by :class:`IDManagerMixin`.
    name : str
        Human-readable name of the parameter.  An empty string is used when
        ``None`` is supplied.
    value : Any
        Parameter value; scalar or array-like.
    """

    next_id = 1
    used_ids = set()

    def __init__(self, name=None, value=None, param_id=None):
        """
        Create a new :class:`EParameter`.

        Parameters
        ----------
        name : str, optional
            Name of the parameter.  If ``None`` an empty string is used.
        value : scalar or array-like, optional
            The value associated with *name*.  Scalars are stored directly;
            array-like objects are converted to a NumPy ``float`` array.
        param_id : int, optional
            Identifier to assign to the parameter.  If omitted the
            :class:`IDManagerMixin` will allocate a new unique identifier.

        Raises
        ------
        TypeError
            If *name* is provided and is not a ``str``.
        """
        self.id = param_id
        self.name = name
        self.value = value

    def __str__(self):
        """
        Return a concise string representation.

        Returns
        -------
        str
            Formatted string ``"EParameter ID: {id} - {name} : {value}"``.
        """
        strout = f"EParameter ID: {self.id:4d} - {self.name:30s} : {self.value}"
        return strout

    @property
    def name(self) -> Optional[str]:
        """Get the parameter name."""
        return self._name

    @name.setter
    def name(self, name: Optional[str]):
        """
        Set the parameter name with type checking.

        Parameters
        ----------
        name : str or None
            The new name.  ``None`` is converted to an empty string.

        Raises
        ------
        TypeError
            If *name* is not a ``str`` when it is not ``None``.
        """
        if name is not None:
            cv.check_type(f'name for EParameter ID="{self._id}"', name, str)
            self._name = name
        else:
            self._name = ""

    def to_xml_element(self) -> ET.Element:
        """
        Convert the parameter to an ``xml.etree.ElementTree`` element.

        Returns
        -------
        xml.etree.ElementTree.Element
            An XML element with tag ``"parameter"`` containing attributes
            ``id``, ``name`` (if non-empty), ``value`` and ``shape``.
        """
        element = ET.Element("parameter")
        element.set("id", str(self._id))
        if len(self.name) > 0:
            element.set("name", str(self._name))
        if isinstance(self.value, (bool, int, float, str)):
            element.set("value", str(self.value))
            element.set("shape", "1")
        else:
            array = np.array(self.value, dtype=float)
            shape = " ".join(str(x) for x in list(np.shape(array)))
            values = array.flatten(order="C").tolist()
            value = " ".join([str(val) for val in values])
            element.set("value", str(value))
            element.set("shape", str(shape))
        return element

    @classmethod
    def from_xml_element(cls, elem: ET.Element):
        """
        Instantiate an :class:`EParameter` from an XML element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            An element with tag ``"parameter"`` produced by
            :meth:`to_xml_element`.

        Returns
        -------
        EParameter
            The reconstructed parameter object.

        Raises
        ------
        ValueError
            If the ``shape`` attribute cannot be parsed into a valid tuple.
        """
        param_id = int(elem.get("id"))
        name = elem.get("name")
        shape = elem.get("shape")
        value = elem.get("value")
        if shape != "1":
            array = np.array(list(value.split(" ")), dtype=float)
            shape = [int(x) for x in shape.split(" ")]
            value = np.reshape(array, tuple(shape), order="C")
        elif value == "True":
            value = True
        elif value == "False":
            value = False
        else:
            try:
                value = float(value)
            except:
                value = str(value)
        return cls(name, value, param_id)


class EParameters(cv.CheckedList):
    """
    Collection of :class:`EParameter` objects.

    The class inherits from :class:`openmc.checkvalue.CheckedList` which
    ensures that only :class:`EParameter` instances can be added.  It
    provides convenient lookup by name and XML import/export utilities.

    Attributes
    ----------
    (none - container behavior is provided by ``CheckedList``)
    """

    def __init__(self, eParameters=None):
        """
        Initialise an empty collection, optionally populating it.

        Parameters
        ----------
        eParameters : iterable of EParameter, optional
            An iterable of existing :class:`EParameter` objects to add to the
            collection during construction.

        Raises
        ------
        TypeError
            If any element in *eParameters* is not an :class:`EParameter`.
        """
        super().__init__(EParameter, "parameter collection")
        if eParameters is not None:
            self += eParameters

    def append(self, eParameter: EParameter):
        """
        Append a new :class:`EParameter` to the collection.

        Parameters
        ----------
        eParameter : EParameter
            The parameter to add.

        Raises
        ------
        TypeError
            If *eParameter* is not an instance of :class:`EParameter`.
        """
        super().append(eParameter)

    def get(self, name, noWarning=False, strictMatch=True) -> EParameter:
        """
        Retrieve a parameter by name.

        Parameters
        ----------
        name : str
            Name (or substring) to search for.
        noWarning : bool, optional
            Suppress warning messages when the name is not found or when
            multiple matches exist.  Default is ``False``.
        strictMatch : bool, optional
            When ``True`` (default) require an exact name match; when
            ``False`` a substring match is performed.

        Returns
        -------
        EParameter or None
            The first matching parameter, or ``None`` if no match is found.

        Warns
        -----
        UserWarning
            If more than one parameter matches *name* and ``noWarning`` is
            ``False``.
        UserWarning
            If no parameter matches *name* and ``noWarning`` is ``False``.
        """
        myParam = None
        for parameter in self:
            if (parameter.name == name and strictMatch) or (
                name in parameter.name and not strictMatch
            ):
                if myParam is not None and not noWarning:
                    warnings.warn(
                        f"EParameters have found at least 2 parameters with name: '{name}'."
                    )
                myParam = parameter
        if myParam is None and not noWarning:
            warnings.warn(f"EParameters have found no parameter with name: '{name}'.")
        return myParam

    def to_xml_element(self) -> ET.Element:
        """
        Convert the entire collection to an XML element.

        Returns
        -------
        xml.etree.ElementTree.Element
            An element with tag ``"parameters"`` containing one child element
            per stored :class:`EParameter`.
        """
        element = ET.Element("parameters")
        for eParameter in self:
            subelement = eParameter.to_xml_element()
            element.append(subelement)
        return element

    def export_to_xml(
        self,
        path: PathLike = "parameters.xml",
    ):
        """
        Write the collection to an XML file.

        Parameters
        ----------
        path : path-like, optional
            Destination directory or file name.  If a directory is supplied,
            ``parameters.xml`` is created inside that directory.  Default is
            ``"parameters.xml"``.

        Raises
        ------
        OSError
            If the file cannot be opened for writing.
        """
        p = Path(path)
        if p.is_dir():
            p /= "parameters.xml"
        element = self.to_xml_element()
        clean_indentation(element, level=1, trailing_indent=False)
        with open(str(p), "w", encoding="utf-8", errors="xmlcharrefreplace") as fh:
            fh.write(ET.tostring(element, encoding="unicode"))

    @classmethod
    def from_xml_element(cls, elem: ET.Element) -> "EParameters":
        """
        Construct a collection from an XML element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            An element with tag ``"parameters"`` as produced by
            :meth:`to_xml_element`.

        Returns
        -------
        EParameters
            A new collection populated with the parsed :class:`EParameter`
            objects.

        Raises
        ------
        ValueError
            If any child ``parameter`` element cannot be parsed.
        """
        parameters = cls()
        for parameter in elem.findall("parameter"):
            parameters.append(EParameter.from_xml_element(parameter))
        return parameters

    @classmethod
    def from_xml(cls, path: PathLike = "parameters.xml") -> "EParameters":
        """
        Load a collection from an XML file.

        Parameters
        ----------
        path : path-like, optional
            Path to the ``parameters.xml`` file.  Default is ``"parameters.xml"``.

        Returns
        -------
        EParameters
            The populated collection.

        Raises
        ------
        OSError
            If the file cannot be opened or read.
        xml.etree.ElementTree.ParseError
            If the XML is malformed.
        """
        tree = ET.parse(path)
        root = tree.getroot()
        return cls.from_xml_element(root)
