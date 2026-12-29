

import pytest

from fern.types.resource import Resource


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Resource.from_xml("<Resource />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert Resource.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Resource.from_xml('<Resource dataUnknown="1"><Unknown a="1">v</Unknown></Resource>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Resource.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Resource.from_xml("<NotTheResource />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Resource.from_xml("<Resource><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Resource.from_xml('<!DOCTYPE Resource [<!ENTITY xxe "injected">]><Resource>&xxe;</Resource>')
