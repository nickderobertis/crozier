

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ClientRoleMapping(UniversalBaseModel):
    id: typing.Optional[str] = None
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    role_id: typing_extensions.Annotated[str, FieldMetadata(alias="roleId"), pydantic.Field(alias="roleId")]
    role: typing.Optional["Role"] = None
    client: typing.Optional["OAuthClient"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .o_auth_client import OAuthClient
from .role import Role
from .role_mapping import RoleMapping

update_forward_refs(ClientRoleMapping, OAuthClient=OAuthClient, Role=Role, RoleMapping=RoleMapping)
