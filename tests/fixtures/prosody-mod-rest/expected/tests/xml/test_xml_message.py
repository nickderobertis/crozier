

import pytest

from fern.types.message import Message


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Message.from_xml(
        '<message><x xmlns="jabber:x:conference" jid="jid" /><x xmlns="jabber:x:oob" /><Reactions xmlns="urn:xmpp:reactions:0" /><Reference xmlns="urn:xmpp:reference:0" uri="uri" type="type" /><reply xmlns="urn:xmpp:reply:0" /><result xmlns="urn:xmpp:mam:2" /><forwarded xmlns="urn:xmpp:forward:0" /></message>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert Message.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Message.from_xml('<message dataUnknown="1"><Unknown a="1">v</Unknown></message>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Message.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Message.from_xml("<NotThemessage />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Message.from_xml("<message><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Message.from_xml('<!DOCTYPE message [<!ENTITY xxe "injected">]><message>&xxe;</message>')
