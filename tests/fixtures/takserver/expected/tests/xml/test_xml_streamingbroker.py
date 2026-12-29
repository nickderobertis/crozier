

import pytest

from fern.types.streamingbroker import Streamingbroker


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Streamingbroker.from_xml('<streamingbroker xmlns="http://bbn.com/marti/xml/config" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Streamingbroker.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Streamingbroker.from_xml(
        '<streamingbroker xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></streamingbroker>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Streamingbroker.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Streamingbroker.from_xml("<NotThestreamingbroker />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Streamingbroker.from_xml('<streamingbroker xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Streamingbroker.from_xml(
            '<!DOCTYPE streamingbroker [<!ENTITY xxe "injected">]><streamingbroker xmlns="http://bbn.com/marti/xml/config">&xxe;</streamingbroker>'
        )
