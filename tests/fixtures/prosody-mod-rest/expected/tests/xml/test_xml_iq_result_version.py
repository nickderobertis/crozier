

import pytest

from fern.types.iq_result_version import IqResultVersion


def test_from_xml_to_xml_round_trips() -> None:
    parsed = IqResultVersion.from_xml('<iq><query xmlns="jabber:iq:version" /></iq>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert IqResultVersion.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = IqResultVersion.from_xml('<iq dataUnknown="1"><Unknown a="1">v</Unknown></iq>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert IqResultVersion.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        IqResultVersion.from_xml("<NotTheiq />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        IqResultVersion.from_xml("<iq><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        IqResultVersion.from_xml('<!DOCTYPE iq [<!ENTITY xxe "injected">]><iq>&xxe;</iq>')
