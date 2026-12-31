

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...core.serialization import FieldMetadata


class RolesFetchResponse(UniversalBaseModel):
    data: typing.List["Role"]
    count: typing.Optional[int] = None
    page: typing.Optional[int] = None
    per_page: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="perPage"), pydantic.Field(alias="perPage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.client_role_mapping import ClientRoleMapping
from ...types.o_auth_client import OAuthClient
from ...types.role import Role
from ...types.role_mapping import RoleMapping

update_forward_refs(
    RolesFetchResponse, ClientRoleMapping=ClientRoleMapping, OAuthClient=OAuthClient, Role=Role, RoleMapping=RoleMapping
)
