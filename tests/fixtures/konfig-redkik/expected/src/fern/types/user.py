

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .user_mfa_type import UserMfaType


class User(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    email: str
    phone: typing.Optional[str] = None
    roles: typing.List["RoleMapping"]
    organization: typing.Optional["Organization"] = None
    organization_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ]
    profile: typing.Optional[typing.Dict[str, typing.Any]] = None
    date_format: typing_extensions.Annotated[str, FieldMetadata(alias="dateFormat"), pydantic.Field(alias="dateFormat")]
    timezone: str
    locale: str
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    deleted_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deletedAt"), pydantic.Field(alias="deletedAt")
    ] = None
    mfa_type: typing_extensions.Annotated[
        typing.Optional[UserMfaType], FieldMetadata(alias="mfaType"), pydantic.Field(alias="mfaType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .client_role_mapping import ClientRoleMapping
from .o_auth_client import OAuthClient
from .role import Role
from .role_mapping import RoleMapping
from .organization import Organization

update_forward_refs(
    User,
    ClientRoleMapping=ClientRoleMapping,
    OAuthClient=OAuthClient,
    Organization=Organization,
    Role=Role,
    RoleMapping=RoleMapping,
)
