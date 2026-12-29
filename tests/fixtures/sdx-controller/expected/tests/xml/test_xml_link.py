

import pytest

from fern.types.link import Link


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Link.from_xml("<link><port /></link>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert Link.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Link.from_xml('<link dataUnknown="1"><Unknown a="1">v</Unknown></link>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Link.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Link.from_xml("<NotThelink />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Link.from_xml("<link><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Link.from_xml('<!DOCTYPE link [<!ENTITY xxe "injected">]><link>&xxe;</link>')
