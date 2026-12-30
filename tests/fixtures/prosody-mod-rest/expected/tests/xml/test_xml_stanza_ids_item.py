

import pytest

from fern.types.stanza_ids_item import StanzaIdsItem


def test_from_xml_to_xml_round_trips() -> None:
    parsed = StanzaIdsItem.from_xml('<stanza-id xmlns="urn:xmpp:sid:0" id="id" by="by" />')
    assert parsed.id == "id"
    assert parsed.by == "by"
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'id="id"' in serialized
    assert 'by="by"' in serialized
    assert StanzaIdsItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = StanzaIdsItem.from_xml(
        '<stanza-id xmlns="urn:xmpp:sid:0" id="id" by="by" dataUnknown="1"><Unknown a="1">v</Unknown></stanza-id>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert StanzaIdsItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_to_xml_escapes_special_characters() -> None:
    model = StanzaIdsItem(id="a & b < c > d \"q\" 'r'", by="by")
    serialized = model.to_xml(xml_declaration=False)
    assert "a & b" not in serialized
    assert "< c" not in serialized
    assert StanzaIdsItem.from_xml(serialized).id == "a & b < c > d \"q\" 'r'"


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        StanzaIdsItem.from_xml("<NotThestanza-id />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        StanzaIdsItem.from_xml('<stanza-id xmlns="urn:xmpp:sid:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        StanzaIdsItem.from_xml(
            '<!DOCTYPE stanza-id [<!ENTITY xxe "injected">]><stanza-id xmlns="urn:xmpp:sid:0">&xxe;</stanza-id>'
        )
