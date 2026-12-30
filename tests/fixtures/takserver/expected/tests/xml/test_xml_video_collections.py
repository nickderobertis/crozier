

import pytest

from fern.types.video_collections import VideoCollections


def test_from_xml_to_xml_round_trips() -> None:
    parsed = VideoCollections.from_xml("<videoCollections><videoCollection /></videoCollections>")
    serialized = parsed.to_xml(xml_declaration=False)
    assert VideoCollections.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = VideoCollections.from_xml(
        '<videoCollections dataUnknown="1"><Unknown a="1">v</Unknown></videoCollections>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert VideoCollections.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        VideoCollections.from_xml("<NotThevideoCollections />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        VideoCollections.from_xml("<videoCollections><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        VideoCollections.from_xml(
            '<!DOCTYPE videoCollections [<!ENTITY xxe "injected">]><videoCollections>&xxe;</videoCollections>'
        )
