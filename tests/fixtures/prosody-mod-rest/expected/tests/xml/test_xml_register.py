

import pytest

from fern.types.register import Register


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Register.from_xml('<query xmlns="jabber:iq:register" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Register.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Register.from_xml('<query xmlns="jabber:iq:register" dataUnknown="1"><Unknown a="1">v</Unknown></query>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Register.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Register.from_xml("<NotThequery />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Register.from_xml('<query xmlns="jabber:iq:register"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Register.from_xml('<!DOCTYPE query [<!ENTITY xxe "injected">]><query xmlns="jabber:iq:register">&xxe;</query>')
