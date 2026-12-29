



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .agent import Agent
    from .agent_properties import AgentProperties
    from .agent_properties_id import AgentPropertiesId
    from .agent_properties_max_tokens import AgentPropertiesMaxTokens
    from .agent_properties_model import AgentPropertiesModel
    from .agent_properties_name import AgentPropertiesName
    from .agent_properties_role import AgentPropertiesRole
    from .agent_properties_system_prompt import AgentPropertiesSystemPrompt
    from .agent_properties_temperature import AgentPropertiesTemperature
    from .agent_properties_tools import AgentPropertiesTools
    from .agent_properties_tools_items import AgentPropertiesToolsItems
    from .error import Error
    from .error_properties import ErrorProperties
    from .error_properties_details import ErrorPropertiesDetails
    from .error_properties_error import ErrorPropertiesError
    from .get_response import GetResponse
    from .post_request_workflow import PostRequestWorkflow
    from .post_response import PostResponse
    from .post_response_properties import PostResponseProperties
    from .post_response_properties_results import PostResponsePropertiesResults
    from .post_response_properties_status import PostResponsePropertiesStatus
    from .post_response_properties_thread_id import PostResponsePropertiesThreadId
    from .project import Project
    from .project_properties import ProjectProperties
    from .project_properties_created_at import ProjectPropertiesCreatedAt
    from .project_properties_description import ProjectPropertiesDescription
    from .project_properties_id import ProjectPropertiesId
    from .project_properties_last_activity_at import ProjectPropertiesLastActivityAt
    from .project_properties_name import ProjectPropertiesName
    from .project_properties_settings import ProjectPropertiesSettings
    from .project_properties_updated_at import ProjectPropertiesUpdatedAt
    from .project_properties_workspace_path import ProjectPropertiesWorkspacePath
    from .saved_workflow import SavedWorkflow
    from .saved_workflow_properties import SavedWorkflowProperties
    from .saved_workflow_properties_created_at import SavedWorkflowPropertiesCreatedAt
    from .saved_workflow_properties_created_by import SavedWorkflowPropertiesCreatedBy
    from .saved_workflow_properties_description import SavedWorkflowPropertiesDescription
    from .saved_workflow_properties_id import SavedWorkflowPropertiesId
    from .saved_workflow_properties_is_template import SavedWorkflowPropertiesIsTemplate
    from .saved_workflow_properties_name import SavedWorkflowPropertiesName
    from .saved_workflow_properties_project_id import SavedWorkflowPropertiesProjectId
    from .saved_workflow_properties_scope import SavedWorkflowPropertiesScope
    from .saved_workflow_properties_source import SavedWorkflowPropertiesSource
    from .saved_workflow_properties_tags import SavedWorkflowPropertiesTags
    from .saved_workflow_properties_tags_items import SavedWorkflowPropertiesTagsItems
    from .saved_workflow_properties_updated_at import SavedWorkflowPropertiesUpdatedAt
    from .saved_workflow_properties_version import SavedWorkflowPropertiesVersion
    from .workflow_definition import WorkflowDefinition
    from .workflow_definition_properties import WorkflowDefinitionProperties
    from .workflow_definition_properties_description import WorkflowDefinitionPropertiesDescription
    from .workflow_definition_properties_id import WorkflowDefinitionPropertiesId
    from .workflow_definition_properties_name import WorkflowDefinitionPropertiesName
    from .workflow_definition_properties_steps import WorkflowDefinitionPropertiesSteps
    from .workflow_step import WorkflowStep
    from .workflow_step_properties import WorkflowStepProperties
    from .workflow_step_properties_agent_id import WorkflowStepPropertiesAgentId
    from .workflow_step_properties_deps import WorkflowStepPropertiesDeps
    from .workflow_step_properties_deps_items import WorkflowStepPropertiesDepsItems
    from .workflow_step_properties_id import WorkflowStepPropertiesId
    from .workflow_step_properties_role import WorkflowStepPropertiesRole
    from .workflow_step_properties_task import WorkflowStepPropertiesTask
_dynamic_imports: typing.Dict[str, str] = {
    "Agent": ".agent",
    "AgentProperties": ".agent_properties",
    "AgentPropertiesId": ".agent_properties_id",
    "AgentPropertiesMaxTokens": ".agent_properties_max_tokens",
    "AgentPropertiesModel": ".agent_properties_model",
    "AgentPropertiesName": ".agent_properties_name",
    "AgentPropertiesRole": ".agent_properties_role",
    "AgentPropertiesSystemPrompt": ".agent_properties_system_prompt",
    "AgentPropertiesTemperature": ".agent_properties_temperature",
    "AgentPropertiesTools": ".agent_properties_tools",
    "AgentPropertiesToolsItems": ".agent_properties_tools_items",
    "Error": ".error",
    "ErrorProperties": ".error_properties",
    "ErrorPropertiesDetails": ".error_properties_details",
    "ErrorPropertiesError": ".error_properties_error",
    "GetResponse": ".get_response",
    "PostRequestWorkflow": ".post_request_workflow",
    "PostResponse": ".post_response",
    "PostResponseProperties": ".post_response_properties",
    "PostResponsePropertiesResults": ".post_response_properties_results",
    "PostResponsePropertiesStatus": ".post_response_properties_status",
    "PostResponsePropertiesThreadId": ".post_response_properties_thread_id",
    "Project": ".project",
    "ProjectProperties": ".project_properties",
    "ProjectPropertiesCreatedAt": ".project_properties_created_at",
    "ProjectPropertiesDescription": ".project_properties_description",
    "ProjectPropertiesId": ".project_properties_id",
    "ProjectPropertiesLastActivityAt": ".project_properties_last_activity_at",
    "ProjectPropertiesName": ".project_properties_name",
    "ProjectPropertiesSettings": ".project_properties_settings",
    "ProjectPropertiesUpdatedAt": ".project_properties_updated_at",
    "ProjectPropertiesWorkspacePath": ".project_properties_workspace_path",
    "SavedWorkflow": ".saved_workflow",
    "SavedWorkflowProperties": ".saved_workflow_properties",
    "SavedWorkflowPropertiesCreatedAt": ".saved_workflow_properties_created_at",
    "SavedWorkflowPropertiesCreatedBy": ".saved_workflow_properties_created_by",
    "SavedWorkflowPropertiesDescription": ".saved_workflow_properties_description",
    "SavedWorkflowPropertiesId": ".saved_workflow_properties_id",
    "SavedWorkflowPropertiesIsTemplate": ".saved_workflow_properties_is_template",
    "SavedWorkflowPropertiesName": ".saved_workflow_properties_name",
    "SavedWorkflowPropertiesProjectId": ".saved_workflow_properties_project_id",
    "SavedWorkflowPropertiesScope": ".saved_workflow_properties_scope",
    "SavedWorkflowPropertiesSource": ".saved_workflow_properties_source",
    "SavedWorkflowPropertiesTags": ".saved_workflow_properties_tags",
    "SavedWorkflowPropertiesTagsItems": ".saved_workflow_properties_tags_items",
    "SavedWorkflowPropertiesUpdatedAt": ".saved_workflow_properties_updated_at",
    "SavedWorkflowPropertiesVersion": ".saved_workflow_properties_version",
    "WorkflowDefinition": ".workflow_definition",
    "WorkflowDefinitionProperties": ".workflow_definition_properties",
    "WorkflowDefinitionPropertiesDescription": ".workflow_definition_properties_description",
    "WorkflowDefinitionPropertiesId": ".workflow_definition_properties_id",
    "WorkflowDefinitionPropertiesName": ".workflow_definition_properties_name",
    "WorkflowDefinitionPropertiesSteps": ".workflow_definition_properties_steps",
    "WorkflowStep": ".workflow_step",
    "WorkflowStepProperties": ".workflow_step_properties",
    "WorkflowStepPropertiesAgentId": ".workflow_step_properties_agent_id",
    "WorkflowStepPropertiesDeps": ".workflow_step_properties_deps",
    "WorkflowStepPropertiesDepsItems": ".workflow_step_properties_deps_items",
    "WorkflowStepPropertiesId": ".workflow_step_properties_id",
    "WorkflowStepPropertiesRole": ".workflow_step_properties_role",
    "WorkflowStepPropertiesTask": ".workflow_step_properties_task",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Agent",
    "AgentProperties",
    "AgentPropertiesId",
    "AgentPropertiesMaxTokens",
    "AgentPropertiesModel",
    "AgentPropertiesName",
    "AgentPropertiesRole",
    "AgentPropertiesSystemPrompt",
    "AgentPropertiesTemperature",
    "AgentPropertiesTools",
    "AgentPropertiesToolsItems",
    "Error",
    "ErrorProperties",
    "ErrorPropertiesDetails",
    "ErrorPropertiesError",
    "GetResponse",
    "PostRequestWorkflow",
    "PostResponse",
    "PostResponseProperties",
    "PostResponsePropertiesResults",
    "PostResponsePropertiesStatus",
    "PostResponsePropertiesThreadId",
    "Project",
    "ProjectProperties",
    "ProjectPropertiesCreatedAt",
    "ProjectPropertiesDescription",
    "ProjectPropertiesId",
    "ProjectPropertiesLastActivityAt",
    "ProjectPropertiesName",
    "ProjectPropertiesSettings",
    "ProjectPropertiesUpdatedAt",
    "ProjectPropertiesWorkspacePath",
    "SavedWorkflow",
    "SavedWorkflowProperties",
    "SavedWorkflowPropertiesCreatedAt",
    "SavedWorkflowPropertiesCreatedBy",
    "SavedWorkflowPropertiesDescription",
    "SavedWorkflowPropertiesId",
    "SavedWorkflowPropertiesIsTemplate",
    "SavedWorkflowPropertiesName",
    "SavedWorkflowPropertiesProjectId",
    "SavedWorkflowPropertiesScope",
    "SavedWorkflowPropertiesSource",
    "SavedWorkflowPropertiesTags",
    "SavedWorkflowPropertiesTagsItems",
    "SavedWorkflowPropertiesUpdatedAt",
    "SavedWorkflowPropertiesVersion",
    "WorkflowDefinition",
    "WorkflowDefinitionProperties",
    "WorkflowDefinitionPropertiesDescription",
    "WorkflowDefinitionPropertiesId",
    "WorkflowDefinitionPropertiesName",
    "WorkflowDefinitionPropertiesSteps",
    "WorkflowStep",
    "WorkflowStepProperties",
    "WorkflowStepPropertiesAgentId",
    "WorkflowStepPropertiesDeps",
    "WorkflowStepPropertiesDepsItems",
    "WorkflowStepPropertiesId",
    "WorkflowStepPropertiesRole",
    "WorkflowStepPropertiesTask",
]
