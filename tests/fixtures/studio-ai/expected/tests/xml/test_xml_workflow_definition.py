

import pytest

from fern.types.workflow_definition import WorkflowDefinition


def test_from_xml_to_xml_round_trips() -> None:
    parsed = WorkflowDefinition.from_xml("<WorkflowDefinition />")
    serialized = parsed.to_xml(xml_declaration=False)
    assert WorkflowDefinition.from_xml(serialized).to_xml(xml_declaration=False) == serialized
    assert parsed.to_xml().startswith('<?xml version="1.0"')
    assert str(parsed) == parsed.to_xml()


def test_from_xml_preserves_unknown_attributes_and_children() -> None:
    parsed = WorkflowDefinition.from_xml(
        '<WorkflowDefinition dataUnknown="1"><Unknown a="1">v</Unknown></WorkflowDefinition>'
    )
    serialized = parsed.to_xml(xml_declaration=False)
    assert 'dataUnknown="1"' in serialized
    assert '<Unknown a="1">v</Unknown>' in serialized
    assert WorkflowDefinition.from_xml(serialized).to_xml(xml_declaration=False) == serialized


def test_from_xml_rejects_wrong_root_element() -> None:
    with pytest.raises(ValueError):
        WorkflowDefinition.from_xml("<NotTheWorkflowDefinition />")


def test_from_xml_rejects_malformed_xml() -> None:
    with pytest.raises(ValueError):
        WorkflowDefinition.from_xml("<WorkflowDefinition><unclosed>")


def test_from_xml_rejects_doctype() -> None:
    with pytest.raises(ValueError):
        WorkflowDefinition.from_xml(
            '<!DOCTYPE WorkflowDefinition [<!ENTITY xxe "injected">]><WorkflowDefinition>&xxe;</WorkflowDefinition>'
        )
