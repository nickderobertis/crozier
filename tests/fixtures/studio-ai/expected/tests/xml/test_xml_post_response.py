

import pytest

from fern.types.post_response import PostResponse


def test_from_xml_to_xml_round_trips() -> None:
    parsed = PostResponse.from_xml("<main />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert PostResponse.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = PostResponse.from_xml('<main dataUnknown="1"><Unknown a="1">v</Unknown></main>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert PostResponse.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        PostResponse.from_xml("<NotThemain />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        PostResponse.from_xml("<main><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        PostResponse.from_xml('<!DOCTYPE main [<!ENTITY xxe "injected">]><main>&xxe;</main>')
