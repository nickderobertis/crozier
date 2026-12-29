

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .organization import Organization
from .workspace import Workspace


class RescaleUser(UniversalBaseModel):
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    email: typing.Optional[str] = None
    full_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName")
    ] = None
    is_rescale_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isRescaleAdmin"), pydantic.Field(alias="isRescaleAdmin")
    ] = None
    is_organization_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isOrganizationAdmin"), pydantic.Field(alias="isOrganizationAdmin")
    ] = None
    is_workspace_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isWorkspaceAdmin"), pydantic.Field(alias="isWorkspaceAdmin")
    ] = None
    is_superuser: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSuperuser"), pydantic.Field(alias="isSuperuser")
    ] = None
    workspace: typing.Optional[Workspace] = None
    organization: typing.Optional[Organization] = None
    rescale_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="rescaleAdmin"), pydantic.Field(alias="rescaleAdmin")
    ] = None
    organization_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="organizationAdmin"), pydantic.Field(alias="organizationAdmin")
    ] = None
    workspace_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="workspaceAdmin"), pydantic.Field(alias="workspaceAdmin")
    ] = None
    superuser: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
