

import pytest

from fern.types.rsm import Rsm


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Rsm.from_xml('<set xmlns="http://jabber.org/protocol/rsm" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Rsm.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Rsm.from_xml(
        '<set xmlns="http://jabber.org/protocol/rsm" dataUnknown="1"><Unknown a="1">v</Unknown></set>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Rsm.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Rsm.from_xml("<NotTheset />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Rsm.from_xml('<set xmlns="http://jabber.org/protocol/rsm"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Rsm.from_xml('<!DOCTYPE set [<!ENTITY xxe "injected">]><set xmlns="http://jabber.org/protocol/rsm">&xxe;</set>')
