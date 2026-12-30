

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthServer(UniversalBaseModel):
    name: typing.Optional[str] = None
    issuer: typing.Optional[str] = None
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    secret: typing.Optional[str] = None
    redirect_uri: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="redirectUri"), pydantic.Field(alias="redirectUri")
    ] = None
    scope: typing.Optional[str] = None
    auth_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authEndpoint"), pydantic.Field(alias="authEndpoint")
    ] = None
    token_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenEndpoint"), pydantic.Field(alias="tokenEndpoint")
    ] = None
    access_token_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accessTokenName"), pydantic.Field(alias="accessTokenName")
    ] = None
    refresh_token_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="refreshTokenName"), pydantic.Field(alias="refreshTokenName")
    ] = None
    trust_all_certs: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="trustAllCerts"), pydantic.Field(alias="trustAllCerts")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
