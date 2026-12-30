

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtcRepository(UniversalBaseModel):
    repository_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="repositoryName"), pydantic.Field(alias="repositoryName")
    ] = None
    successfully_created: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="successfullyCreated"), pydantic.Field(alias="successfullyCreated")
    ] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    registry_uri: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="registryURI"), pydantic.Field(alias="registryURI")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
