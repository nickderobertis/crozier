

import pytest

from fern.types.upload_slot_put_headers_item import UploadSlotPutHeadersItem


def test_from_xml_to_xml_round_trips() -> None:
    parsed = UploadSlotPutHeadersItem.from_xml('<header name="Authorization" />')
    assert parsed.name == "Authorization"
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'name="Authorization"' in serialized
    assert UploadSlotPutHeadersItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = UploadSlotPutHeadersItem.from_xml(
        '<header name="Authorization" dataUnknown="1"><Unknown a="1">v</Unknown></header>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert UploadSlotPutHeadersItem.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_keeps_unknown_enum_values() -> None:
    parsed = UploadSlotPutHeadersItem.from_xml('<header name="bogus-value" />')
    assert 'name="bogus-value"' in parsed.to_xml(xml_declaration=False)


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        UploadSlotPutHeadersItem.from_xml("<NotTheheader />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        UploadSlotPutHeadersItem.from_xml("<header><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        UploadSlotPutHeadersItem.from_xml('<!DOCTYPE header [<!ENTITY xxe "injected">]><header>&xxe;</header>')
