

import pytest

from fern.types.network import Network


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Network.from_xml(
        '<network xmlns="http://bbn.com/marti/xml/config"><filter xmlns="http://bbn.com/marti/xml/config" /></network>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert Network.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Network.from_xml(
        '<network xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></network>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Network.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Network.from_xml("<NotThenetwork />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Network.from_xml('<network xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Network.from_xml(
            '<!DOCTYPE network [<!ENTITY xxe "injected">]><network xmlns="http://bbn.com/marti/xml/config">&xxe;</network>'
        )
