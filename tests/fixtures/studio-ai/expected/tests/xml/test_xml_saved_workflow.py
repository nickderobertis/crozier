

import pytest

from fern.types.saved_workflow import SavedWorkflow


def test_from_xml_to_xml_round_trips() -> None:
    parsed = SavedWorkflow.from_xml("<SavedWorkflow />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert SavedWorkflow.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = SavedWorkflow.from_xml('<SavedWorkflow dataUnknown="1"><Unknown a="1">v</Unknown></SavedWorkflow>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert SavedWorkflow.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        SavedWorkflow.from_xml("<NotTheSavedWorkflow />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        SavedWorkflow.from_xml("<SavedWorkflow><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        SavedWorkflow.from_xml(
            '<!DOCTYPE SavedWorkflow [<!ENTITY xxe "injected">]><SavedWorkflow>&xxe;</SavedWorkflow>'
        )
