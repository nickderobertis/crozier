

import pytest

from fern.types.upload_request import UploadRequest


def test_from_xml_to_xml_round_trips() -> None:
    parsed = UploadRequest.from_xml('<request xmlns="urn:xmpp:http:upload:0" filename="filename" size="1" />')
    assert parsed.filename == "filename"
    assert parsed.size == 1
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'filename="filename"' in serialized
    assert 'size="1"' in serialized
    assert UploadRequest.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = UploadRequest.from_xml(
        '<request xmlns="urn:xmpp:http:upload:0" filename="filename" size="1" dataUnknown="1"><Unknown a="1">v</Unknown></request>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert UploadRequest.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_to_xml_escapes_special_characters() -> None:
    model = UploadRequest(filename="a & b < c > d \"q\" 'r'", size=1)
    serialized = model.to_xml(xml_declaration=False)
    assert "a & b" not in serialized
    assert "< c" not in serialized
    assert UploadRequest.from_xml(serialized).filename == "a & b < c > d \"q\" 'r'"


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        UploadRequest.from_xml("<NotTherequest />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        UploadRequest.from_xml('<request xmlns="urn:xmpp:http:upload:0"><unclosed>')


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        UploadRequest.from_xml(
            '<!DOCTYPE request [<!ENTITY xxe "injected">]><request xmlns="urn:xmpp:http:upload:0">&xxe;</request>'
        )
