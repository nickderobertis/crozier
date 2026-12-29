

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .project_properties_created_at import ProjectPropertiesCreatedAt
from .project_properties_description import ProjectPropertiesDescription
from .project_properties_id import ProjectPropertiesId
from .project_properties_last_activity_at import ProjectPropertiesLastActivityAt
from .project_properties_name import ProjectPropertiesName
from .project_properties_settings import ProjectPropertiesSettings
from .project_properties_updated_at import ProjectPropertiesUpdatedAt
from .project_properties_workspace_path import ProjectPropertiesWorkspacePath


class ProjectProperties(UniversalBaseModel):
    id: typing.Optional[ProjectPropertiesId] = None
    name: typing.Optional[ProjectPropertiesName] = None
    description: typing.Optional[ProjectPropertiesDescription] = None
    workspace_path: typing_extensions.Annotated[
        typing.Optional[ProjectPropertiesWorkspacePath],
        FieldMetadata(alias="workspacePath"),
        pydantic.Field(alias="workspacePath"),
    ] = None
    settings: typing.Optional[ProjectPropertiesSettings] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[ProjectPropertiesCreatedAt], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[ProjectPropertiesUpdatedAt], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    last_activity_at: typing_extensions.Annotated[
        typing.Optional[ProjectPropertiesLastActivityAt],
        FieldMetadata(alias="lastActivityAt"),
        pydantic.Field(alias="lastActivityAt"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
