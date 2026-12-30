

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtcProjectLimit(UniversalBaseModel):
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    v_cp_us: typing_extensions.Annotated[int, FieldMetadata(alias="vCPUs"), pydantic.Field(alias="vCPUs")]
    updated_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    id: typing.Optional[int] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    modifier_role: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifierRole"),
        pydantic.Field(alias="modifierRole", description="The highest role that can modify this limit"),
    ] = None
    """
    The highest role that can modify this limit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
