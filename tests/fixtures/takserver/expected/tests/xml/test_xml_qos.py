

import pytest

from fern.types.qos import Qos


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Qos.from_xml(
        '<qos xmlns="http://bbn.com/marti/xml/config"><deliveryRateLimiter xmlns="http://bbn.com/marti/xml/config" /><readRateLimiter xmlns="http://bbn.com/marti/xml/config" /><dosRateLimiter xmlns="http://bbn.com/marti/xml/config" /></qos>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert Qos.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Qos.from_xml(
        '<qos xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></qos>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Qos.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Qos.from_xml("<NotTheqos />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Qos.from_xml('<qos xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Qos.from_xml(
            '<!DOCTYPE qos [<!ENTITY xxe "injected">]><qos xmlns="http://bbn.com/marti/xml/config">&xxe;</qos>'
        )
