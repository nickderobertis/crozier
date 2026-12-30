

import pytest

from fern.types.mission_change import MissionChange


def test_from_xml_to_xml_round_trips() -> None:
    parsed = MissionChange.from_xml("<MissionChange><Details /><Resource /></MissionChange>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert MissionChange.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = MissionChange.from_xml('<MissionChange dataUnknown="1"><Unknown a="1">v</Unknown></MissionChange>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert MissionChange.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_preserves_child_order() -> None:
    parsed = MissionChange.from_xml("<MissionChange><Details /><Resource /><Details /></MissionChange>")
    assert "<Details /><Resource /><Details />" in parsed.to_xml(xml_declaration=False)


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        MissionChange.from_xml("<NotTheMissionChange />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        MissionChange.from_xml("<MissionChange><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        MissionChange.from_xml(
            '<!DOCTYPE MissionChange [<!ENTITY xxe "injected">]><MissionChange>&xxe;</MissionChange>'
        )
