

import pytest

from fern.workflow_execution.types.post_api_invoke_response import PostApiInvokeResponse


def test_from_xml_to_xml_round_trips() -> None:
    parsed = PostApiInvokeResponse.from_xml("<main />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert PostApiInvokeResponse.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = PostApiInvokeResponse.from_xml('<main dataUnknown="1"><Unknown a="1">v</Unknown></main>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert PostApiInvokeResponse.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        PostApiInvokeResponse.from_xml("<NotThemain />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        PostApiInvokeResponse.from_xml("<main><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        PostApiInvokeResponse.from_xml('<!DOCTYPE main [<!ENTITY xxe "injected">]><main>&xxe;</main>')
