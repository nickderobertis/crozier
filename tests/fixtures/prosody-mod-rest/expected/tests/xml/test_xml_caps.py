

import pytest

from fern.types.caps import Caps


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Caps.from_xml('<c xmlns="http://jabber.org/protocol/caps" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Caps.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Caps.from_xml('<c xmlns="http://jabber.org/protocol/caps" dataUnknown="1"><Unknown a="1">v</Unknown></c>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Caps.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Caps.from_xml("<NotThec />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Caps.from_xml('<c xmlns="http://jabber.org/protocol/caps"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Caps.from_xml('<!DOCTYPE c [<!ENTITY xxe "injected">]><c xmlns="http://jabber.org/protocol/caps">&xxe;</c>')
