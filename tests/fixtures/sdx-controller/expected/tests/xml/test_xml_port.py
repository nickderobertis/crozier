

import pytest

from fern.types.port import Port


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Port.from_xml("<port />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert Port.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Port.from_xml('<port dataUnknown="1"><Unknown a="1">v</Unknown></port>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Port.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Port.from_xml("<NotTheport />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Port.from_xml("<port><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Port.from_xml('<!DOCTYPE port [<!ENTITY xxe "injected">]><port>&xxe;</port>')
