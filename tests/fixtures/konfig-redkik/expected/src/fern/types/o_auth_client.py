

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class OAuthClient(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    redirect_uris: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="redirectUris"),
        pydantic.Field(alias="redirectUris"),
    ] = None
    allowed_grants: typing_extensions.Annotated[
        typing.List[typing.Any], FieldMetadata(alias="allowedGrants"), pydantic.Field(alias="allowedGrants")
    ]
    organization_id: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="organizationId"),
        pydantic.Field(alias="organizationId"),
    ] = None
    roles: typing.Optional["ClientRoleMapping"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .client_role_mapping import ClientRoleMapping
from .role import Role
from .role_mapping import RoleMapping

update_forward_refs(OAuthClient, ClientRoleMapping=ClientRoleMapping, Role=Role, RoleMapping=RoleMapping)
