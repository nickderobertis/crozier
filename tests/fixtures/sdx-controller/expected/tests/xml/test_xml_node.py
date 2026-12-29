

import pytest

from fern.types.node import Node


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Node.from_xml("<node><port /></node>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert Node.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Node.from_xml('<node dataUnknown="1"><Unknown a="1">v</Unknown></node>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Node.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Node.from_xml("<NotThenode />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Node.from_xml("<node><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Node.from_xml('<!DOCTYPE node [<!ENTITY xxe "injected">]><node>&xxe;</node>')
