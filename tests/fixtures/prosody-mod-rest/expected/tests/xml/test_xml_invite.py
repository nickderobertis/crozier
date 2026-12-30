

import pytest

from fern.types.invite import Invite


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Invite.from_xml('<x xmlns="jabber:x:conference" jid="jid" />')
    assert parsed.jid == "jid"
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'jid="jid"' in serialized
    assert Invite.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Invite.from_xml('<x xmlns="jabber:x:conference" jid="jid" dataUnknown="1"><Unknown a="1">v</Unknown></x>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Invite.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_to_xml_escapes_special_characters() -> None:
    model = Invite(jid="a & b < c > d \"q\" 'r'")
    serialized = model.to_xml(xml_declaration=False)
    assert "a & b" not in serialized
    assert "< c" not in serialized
    assert Invite.from_xml(serialized).jid == "a & b < c > d \"q\" 'r'"


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Invite.from_xml("<NotThex />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Invite.from_xml('<x xmlns="jabber:x:conference"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Invite.from_xml('<!DOCTYPE x [<!ENTITY xxe "injected">]><x xmlns="jabber:x:conference">&xxe;</x>')
