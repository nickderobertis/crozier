

import pytest

from fern.types.extdisco_services_item import ExtdiscoServicesItem


def test_from_xml_to_xml_round_trips() -> None:
    parsed = ExtdiscoServicesItem.from_xml('<service type="type" host="host" />')
    assert parsed.type == "type"
    assert parsed.host == "host"
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'type="type"' in serialized
    assert 'host="host"' in serialized
    assert ExtdiscoServicesItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = ExtdiscoServicesItem.from_xml(
        '<service type="type" host="host" dataUnknown="1"><Unknown a="1">v</Unknown></service>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert ExtdiscoServicesItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_to_xml_escapes_special_characters() -> None:
    model = ExtdiscoServicesItem(type="a & b < c > d \"q\" 'r'", host="host")
    serialized = model.to_xml(xml_declaration=False)
    assert "a & b" not in serialized
    assert "< c" not in serialized
    assert ExtdiscoServicesItem.from_xml(serialized).type == "a & b < c > d \"q\" 'r'"


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        ExtdiscoServicesItem.from_xml("<NotTheservice />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        ExtdiscoServicesItem.from_xml("<service><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        ExtdiscoServicesItem.from_xml('<!DOCTYPE service [<!ENTITY xxe "injected">]><service>&xxe;</service>')
