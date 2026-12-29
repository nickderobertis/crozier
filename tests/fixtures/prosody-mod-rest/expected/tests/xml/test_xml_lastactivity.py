

import pytest

from fern.types.lastactivity import Lastactivity


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Lastactivity.from_xml('<query xmlns="jabber:iq:last" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Lastactivity.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Lastactivity.from_xml('<query xmlns="jabber:iq:last" dataUnknown="1"><Unknown a="1">v</Unknown></query>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Lastactivity.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Lastactivity.from_xml("<NotThequery />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Lastactivity.from_xml('<query xmlns="jabber:iq:last"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Lastactivity.from_xml('<!DOCTYPE query [<!ENTITY xxe "injected">]><query xmlns="jabber:iq:last">&xxe;</query>')
