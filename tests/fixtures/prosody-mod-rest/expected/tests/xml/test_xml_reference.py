

import pytest

from fern.types.reference import Reference


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Reference.from_xml('<Reference xmlns="urn:xmpp:reference:0" uri="uri" type="type" />')
    assert parsed.uri == "uri"
    assert parsed.type == "type"
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'uri="uri"' in serialized
    assert 'type="type"' in serialized
    assert Reference.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Reference.from_xml(
        '<Reference xmlns="urn:xmpp:reference:0" uri="uri" type="type" dataUnknown="1"><Unknown a="1">v</Unknown></Reference>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Reference.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_to_xml_escapes_special_characters() -> None:
    model = Reference(uri="a & b < c > d \"q\" 'r'", type="type")
    serialized = model.to_xml(xml_declaration=False)
    assert "a & b" not in serialized
    assert "< c" not in serialized
    assert Reference.from_xml(serialized).uri == "a & b < c > d \"q\" 'r'"


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Reference.from_xml("<NotTheReference />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Reference.from_xml('<Reference xmlns="urn:xmpp:reference:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Reference.from_xml(
            '<!DOCTYPE Reference [<!ENTITY xxe "injected">]><Reference xmlns="urn:xmpp:reference:0">&xxe;</Reference>'
        )
