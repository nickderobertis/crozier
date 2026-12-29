

import pytest

from fern.types.connection_v2 import ConnectionV2


def test_from_xml_to_xml_round_trips() -> None:
    parsed = ConnectionV2.from_xml("<Connection><link /><link /></Connection>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert ConnectionV2.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = ConnectionV2.from_xml('<Connection dataUnknown="1"><Unknown a="1">v</Unknown></Connection>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert ConnectionV2.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        ConnectionV2.from_xml("<NotTheConnection />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        ConnectionV2.from_xml("<Connection><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        ConnectionV2.from_xml('<!DOCTYPE Connection [<!ENTITY xxe "injected">]><Connection>&xxe;</Connection>')
