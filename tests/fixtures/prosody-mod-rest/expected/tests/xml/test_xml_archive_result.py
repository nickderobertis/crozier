

import pytest

from fern.types.archive_result import ArchiveResult


def test_from_xml_to_xml_round_trips() -> None:
    parsed = ArchiveResult.from_xml('<result xmlns="urn:xmpp:mam:2"><forwarded xmlns="urn:xmpp:forward:0" /></result>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert ArchiveResult.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = ArchiveResult.from_xml(
        '<result xmlns="urn:xmpp:mam:2" dataUnknown="1"><Unknown a="1">v</Unknown></result>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert ArchiveResult.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        ArchiveResult.from_xml("<NotTheresult />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        ArchiveResult.from_xml('<result xmlns="urn:xmpp:mam:2"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        ArchiveResult.from_xml(
            '<!DOCTYPE result [<!ENTITY xxe "injected">]><result xmlns="urn:xmpp:mam:2">&xxe;</result>'
        )
