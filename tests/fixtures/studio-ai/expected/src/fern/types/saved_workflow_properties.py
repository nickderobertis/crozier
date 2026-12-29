

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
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
from .saved_workflow_properties_updated_at import SavedWorkflowPropertiesUpdatedAt
from .saved_workflow_properties_version import SavedWorkflowPropertiesVersion
from .workflow_definition import WorkflowDefinition


class SavedWorkflowProperties(UniversalBaseModel):
    id: typing.Optional[SavedWorkflowPropertiesId] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[SavedWorkflowPropertiesProjectId],
        FieldMetadata(alias="projectId"),
        pydantic.Field(alias="projectId"),
    ] = None
    name: typing.Optional[SavedWorkflowPropertiesName] = None
    description: typing.Optional[SavedWorkflowPropertiesDescription] = None
    definition: typing.Optional[WorkflowDefinition] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[SavedWorkflowPropertiesCreatedBy],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy"),
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[SavedWorkflowPropertiesCreatedAt],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt"),
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[SavedWorkflowPropertiesUpdatedAt],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt"),
    ] = None
    version: typing.Optional[SavedWorkflowPropertiesVersion] = None
    tags: typing.Optional[SavedWorkflowPropertiesTags] = None
    is_template: typing_extensions.Annotated[
        typing.Optional[SavedWorkflowPropertiesIsTemplate],
        FieldMetadata(alias="isTemplate"),
        pydantic.Field(alias="isTemplate"),
    ] = None
    source: typing.Optional[SavedWorkflowPropertiesSource] = None
    scope: typing.Optional[SavedWorkflowPropertiesScope] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
