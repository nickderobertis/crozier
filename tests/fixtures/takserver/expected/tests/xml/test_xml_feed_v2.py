

import pytest

from fern.types.feed_v2 import FeedV2


def test_from_xml_to_xml_round_trips() -> None:
    parsed = FeedV2.from_xml("<feed />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert FeedV2.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = FeedV2.from_xml('<feed dataUnknown="1"><Unknown a="1">v</Unknown></feed>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert FeedV2.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        FeedV2.from_xml("<NotThefeed />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        FeedV2.from_xml("<feed><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        FeedV2.from_xml('<!DOCTYPE feed [<!ENTITY xxe "injected">]><feed>&xxe;</feed>')
