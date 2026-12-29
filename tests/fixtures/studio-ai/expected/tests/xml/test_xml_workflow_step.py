

import pytest

from fern.types.workflow_step import WorkflowStep


def test_from_xml_to_xml_round_trips() -> None:
    parsed = WorkflowStep.from_xml("<WorkflowStep />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert WorkflowStep.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = WorkflowStep.from_xml('<WorkflowStep dataUnknown="1"><Unknown a="1">v</Unknown></WorkflowStep>')
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert WorkflowStep.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        WorkflowStep.from_xml("<NotTheWorkflowStep />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        WorkflowStep.from_xml("<WorkflowStep><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        WorkflowStep.from_xml('<!DOCTYPE WorkflowStep [<!ENTITY xxe "injected">]><WorkflowStep>&xxe;</WorkflowStep>')
