

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abac import Abac


class Role(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    description: typing.Optional[str] = None
    organization_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ] = None
    mappings: typing.Optional[typing.List["RoleMapping"]] = None
    client_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List["ClientRoleMapping"]],
        FieldMetadata(alias="clientMappings"),
        pydantic.Field(alias="clientMappings"),
    ] = None
    abac: typing.List[Abac]
    data: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .client_role_mapping import ClientRoleMapping
from .o_auth_client import OAuthClient
from .role_mapping import RoleMapping

update_forward_refs(Role, ClientRoleMapping=ClientRoleMapping, OAuthClient=OAuthClient, RoleMapping=RoleMapping)
