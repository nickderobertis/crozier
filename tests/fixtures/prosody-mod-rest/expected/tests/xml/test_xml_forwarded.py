

import pytest

from fern.types.forwarded import Forwarded


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Forwarded.from_xml('<forwarded xmlns="urn:xmpp:forward:0"><message /></forwarded>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Forwarded.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Forwarded.from_xml(
        '<forwarded xmlns="urn:xmpp:forward:0" dataUnknown="1"><Unknown a="1">v</Unknown></forwarded>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Forwarded.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Forwarded.from_xml("<NotTheforwarded />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Forwarded.from_xml('<forwarded xmlns="urn:xmpp:forward:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Forwarded.from_xml(
            '<!DOCTYPE forwarded [<!ENTITY xxe "injected">]><forwarded xmlns="urn:xmpp:forward:0">&xxe;</forwarded>'
        )
