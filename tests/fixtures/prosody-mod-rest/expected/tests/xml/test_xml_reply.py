

import pytest

from fern.types.reply import Reply


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Reply.from_xml('<reply xmlns="urn:xmpp:reply:0" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Reply.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Reply.from_xml('<reply xmlns="urn:xmpp:reply:0" dataUnknown="1"><Unknown a="1">v</Unknown></reply>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Reply.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Reply.from_xml("<NotThereply />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Reply.from_xml('<reply xmlns="urn:xmpp:reply:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Reply.from_xml('<!DOCTYPE reply [<!ENTITY xxe "injected">]><reply xmlns="urn:xmpp:reply:0">&xxe;</reply>')
