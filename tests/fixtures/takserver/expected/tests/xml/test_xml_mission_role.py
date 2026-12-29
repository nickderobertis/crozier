

import pytest

from fern.types.mission_role import MissionRole


def test_from_xml_to_xml_round_trips() -> None:
    parsed = MissionRole.from_xml("<role />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert MissionRole.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = MissionRole.from_xml('<role dataUnknown="1"><Unknown a="1">v</Unknown></role>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert MissionRole.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        MissionRole.from_xml("<NotTherole />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        MissionRole.from_xml("<role><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        MissionRole.from_xml('<!DOCTYPE role [<!ENTITY xxe "injected">]><role>&xxe;</role>')
