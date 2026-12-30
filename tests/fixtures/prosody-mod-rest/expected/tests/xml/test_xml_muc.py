

import pytest

from fern.types.muc import Muc


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Muc.from_xml('<x xmlns="http://jabber.org/protocol/muc" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Muc.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Muc.from_xml('<x xmlns="http://jabber.org/protocol/muc" dataUnknown="1"><Unknown a="1">v</Unknown></x>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Muc.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Muc.from_xml("<NotThex />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Muc.from_xml('<x xmlns="http://jabber.org/protocol/muc"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Muc.from_xml('<!DOCTYPE x [<!ENTITY xxe "injected">]><x xmlns="http://jabber.org/protocol/muc">&xxe;</x>')
