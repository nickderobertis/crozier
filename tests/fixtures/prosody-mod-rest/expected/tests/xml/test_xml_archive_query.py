

import pytest

from fern.types.archive_query import ArchiveQuery


def test_from_xml_to_xml_round_trips() -> None:
    parsed = ArchiveQuery.from_xml(
        '<query xmlns="urn:xmpp:mam:2"><set xmlns="http://jabber.org/protocol/rsm" /></query>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert ArchiveQuery.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = ArchiveQuery.from_xml('<query xmlns="urn:xmpp:mam:2" dataUnknown="1"><Unknown a="1">v</Unknown></query>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert ArchiveQuery.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        ArchiveQuery.from_xml("<NotThequery />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        ArchiveQuery.from_xml('<query xmlns="urn:xmpp:mam:2"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        ArchiveQuery.from_xml('<!DOCTYPE query [<!ENTITY xxe "injected">]><query xmlns="urn:xmpp:mam:2">&xxe;</query>')
