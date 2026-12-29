

import pytest

from fern.types.configuration import Configuration


def test_from_xml_to_xml_round_trips() -> None:
    parsed = Configuration.from_xml(
        '<Configuration xmlns="http://bbn.com/marti/xml/config"><network xmlns="http://bbn.com/marti/xml/config" /><auth xmlns="http://bbn.com/marti/xml/config" /><submission xmlns="http://bbn.com/marti/xml/config" /><subscription xmlns="http://bbn.com/marti/xml/config" /><repository xmlns="http://bbn.com/marti/xml/config" /><repeater xmlns="http://bbn.com/marti/xml/config" /><filter xmlns="http://bbn.com/marti/xml/config" /><buffer xmlns="http://bbn.com/marti/xml/config" /><dissemination xmlns="http://bbn.com/marti/xml/config" /><certificateSigning xmlns="http://bbn.com/marti/xml/config" /><logging xmlns="http://bbn.com/marti/xml/config" /><security xmlns="http://bbn.com/marti/xml/config" /><ferry xmlns="http://bbn.com/marti/xml/config" /><async xmlns="http://bbn.com/marti/xml/config" /><federation xmlns="http://bbn.com/marti/xml/config" /><geocache xmlns="http://bbn.com/marti/xml/config" /><citrap xmlns="http://bbn.com/marti/xml/config" /><xmpp xmlns="http://bbn.com/marti/xml/config" /><plugins xmlns="http://bbn.com/marti/xml/config" /><cluster xmlns="http://bbn.com/marti/xml/config" /><docs xmlns="http://bbn.com/marti/xml/config" /><email xmlns="http://bbn.com/marti/xml/config" /><locate xmlns="http://bbn.com/marti/xml/config" /><vbm xmlns="http://bbn.com/marti/xml/config" /></Configuration>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert Configuration.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = Configuration.from_xml(
        '<Configuration xmlns="http://bbn.com/marti/xml/config" dataUnknown="1"><Unknown a="1">v</Unknown></Configuration>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert Configuration.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        Configuration.from_xml("<NotTheConfiguration />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        Configuration.from_xml('<Configuration xmlns="http://bbn.com/marti/xml/config"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        Configuration.from_xml(
            '<!DOCTYPE Configuration [<!ENTITY xxe "injected">]><Configuration xmlns="http://bbn.com/marti/xml/config">&xxe;</Configuration>'
        )
