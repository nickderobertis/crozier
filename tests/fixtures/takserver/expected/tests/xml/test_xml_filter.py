

import pytest

from fern.types.filter import Filter


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Filter.from_xml(
        '<filter xmlns="http://bbn.com/marti/xml/config"><thumbnail xmlns="http://bbn.com/marti/xml/config" /><urladd xmlns="http://bbn.com/marti/xml/config" /><flowtag xmlns="http://bbn.com/marti/xml/config" /><streamingbroker xmlns="http://bbn.com/marti/xml/config" /><dropfilter xmlns="http://bbn.com/marti/xml/config" /><injectionfilter xmlns="http://bbn.com/marti/xml/config" /><scrubber xmlns="http://bbn.com/marti/xml/config" /><geospatialFilter xmlns="http://bbn.com/marti/xml/config" /><qos xmlns="http://bbn.com/marti/xml/config" /><contact-api xmlns="http://bbn.com/marti/xml/config" /></filter>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert Filter.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Filter.from_xml(
        '<filter xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></filter>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Filter.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Filter.from_xml("<NotThefilter />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Filter.from_xml('<filter xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Filter.from_xml(
            '<!DOCTYPE filter [<!ENTITY xxe "injected">]><filter xmlns="http://bbn.com/marti/xml/config">&xxe;</filter>'
        )
