

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Client(UniversalBaseModel):
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    secret: typing.Optional[str] = None
    redirect_uri: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="redirectUri"), pydantic.Field(alias="redirectUri")
    ] = None
    resource_ids: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceIds"), pydantic.Field(alias="resourceIds")
    ] = None
    scope: typing.Optional[str] = None
    authorized_grant_types: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authorizedGrantTypes"), pydantic.Field(alias="authorizedGrantTypes")
    ] = None
    authorities: typing.Optional[str] = None
    autoapprove: typing.Optional[str] = None
    refresh_token_validity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="refreshTokenValidity"), pydantic.Field(alias="refreshTokenValidity")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
