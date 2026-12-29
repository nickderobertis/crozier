

import pytest

from fern.types.reactions import Reactions


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Reactions.from_xml('<Reactions xmlns="urn:xmpp:reactions:0" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Reactions.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Reactions.from_xml(
        '<Reactions xmlns="urn:xmpp:reactions:0" dataUnknown="1"><Unknown a="1">v</Unknown></Reactions>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Reactions.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Reactions.from_xml("<NotTheReactions />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Reactions.from_xml('<Reactions xmlns="urn:xmpp:reactions:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Reactions.from_xml(
            '<!DOCTYPE Reactions [<!ENTITY xxe "injected">]><Reactions xmlns="urn:xmpp:reactions:0">&xxe;</Reactions>'
        )
