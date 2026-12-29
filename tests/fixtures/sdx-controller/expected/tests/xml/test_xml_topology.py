

import pytest

from fern.types.topology import Topology


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Topology.from_xml("<topology><node /><link /></topology>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert Topology.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Topology.from_xml('<topology dataUnknown="1"><Unknown a="1">v</Unknown></topology>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Topology.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_preserves_child_order() -> None:
    parsed = Topology.from_xml("<topology><node /><link /><node /></topology>")
    assert "<node /><link /><node />" in parsed.to_xml(xml_declaration=False)


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Topology.from_xml("<NotThetopology />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Topology.from_xml("<topology><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Topology.from_xml('<!DOCTYPE topology [<!ENTITY xxe "injected">]><topology>&xxe;</topology>')
