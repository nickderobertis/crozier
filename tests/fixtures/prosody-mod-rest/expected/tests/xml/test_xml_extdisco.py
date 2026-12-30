

import pytest

from fern.types.extdisco import Extdisco


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Extdisco.from_xml('<services xmlns="urn:xmpp:extdisco:2"><service type="type" host="host" /></services>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Extdisco.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Extdisco.from_xml(
        '<services xmlns="urn:xmpp:extdisco:2" dataUnknown="1"><Unknown a="1">v</Unknown></services>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Extdisco.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Extdisco.from_xml("<NotTheservices />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Extdisco.from_xml('<services xmlns="urn:xmpp:extdisco:2"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Extdisco.from_xml(
            '<!DOCTYPE services [<!ENTITY xxe "injected">]><services xmlns="urn:xmpp:extdisco:2">&xxe;</services>'
        )
