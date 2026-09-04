# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
import xml.etree.ElementTree as ET


# ************************************************************* Helper functions
def reset_Params():
    elsa.EParameter.next_id = 1
    elsa.EParameter.used_ids = set()


# ********************************************************************* Fixtures
@pytest.fixture
def EParameter_init():
    reset_Params()
    return elsa.EParameter()


@pytest.fixture
def EParameters_init():
    reset_Params()
    param1 = elsa.EParameter(param_id=1, name="param1", value=1)
    param2 = elsa.EParameter(param_id=2, name="param2", value=2.0)
    param3 = elsa.EParameter(param_id=3, name="param3", value=[4.0, 5.0, 6.0])
    param4 = elsa.EParameter(param_id=4, name="param4", value=True)
    param5 = elsa.EParameter(param_id=5, name="", value=False)
    param6 = elsa.EParameter(param_id=6, name="", value="A String")
    param7 = elsa.EParameter(value=[[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    params = elsa.EParameters([param1, param2, param3, param4, param5, param6, param7])
    return params


# ************************************************************************ Tests
def test_EParameter_init(EParameter_init):
    eParameter = EParameter_init
    assert eParameter.name == ""
    assert eParameter.value is None


def test_EParameter_str(EParameter_init):
    eParameter = EParameter_init
    assert (
        str(eParameter) == "EParameter ID:    1 -                                : None"
    )


def test_EParameters_init(EParameters_init):
    eParameters = EParameters_init
    assert len(eParameters) == 7
    assert eParameters[2].name == "param3"
    assert eParameters[3].value == True


def test_EMaterials_append(EParameters_init):
    reset_Params()
    eParameters = elsa.EParameters()
    eParameters.append(EParameters_init[0])
    assert len(eParameters) == 1


def test_EParameters_get(EParameters_init):
    eParameters = EParameters_init
    with pytest.warns(
        UserWarning, match="EParameters have found at least 2 parameters with name: ''."
    ):
        eParameter0 = eParameters.get("")
    eParameter1 = eParameters.get("param4")
    with pytest.warns(
        UserWarning, match="EParameters have found no parameter with name: 'none'."
    ):
        eParameter2 = eParameters.get("none")
    assert eParameter0 is not None
    assert eParameter1 is not None
    assert eParameter2 is None


def test_export_to_xml(EParameters_init, tmp_path):
    EParameters_init.export_to_xml(tmp_path)
    assert (tmp_path / "parameters.xml").exists()


def test_from_xml_element(parameters_xml):
    reset_Params()
    eParameters = elsa.EParameters.from_xml_element(parameters_xml)
    assert len(eParameters) == 7
    assert eParameters[1].name == "param2"
    assert (eParameters[2].value == [4.0, 5.0, 6.0]).all()


def test_from_xml():
    reset_Params()
    eParameters = elsa.EParameters.from_xml("tests/unit_tests/parameters.xml")
    assert len(eParameters) == 7
    assert eParameters[1].name == "param2"
    assert (eParameters[2].value == [4.0, 5.0, 6.0]).all()
