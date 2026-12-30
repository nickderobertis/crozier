

import pytest

from fern.types.flowtag import Flowtag


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Flowtag.from_xml('<flowtag xmlns="http://bbn.com/marti/xml/config" />')
    serialized = parsed.to_xml(xml_declaration=False)
    assert Flowtag.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Flowtag.from_xml(
        '<flowtag xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></flowtag>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Flowtag.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Flowtag.from_xml("<NotTheflowtag />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Flowtag.from_xml('<flowtag xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Flowtag.from_xml(
            '<!DOCTYPE flowtag [<!ENTITY xxe "injected">]><flowtag xmlns="http://bbn.com/marti/xml/config">&xxe;</flowtag>'
        )
