

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .header import Header


class Connector(UniversalBaseModel):
    header: typing.Optional[typing.List[Header]] = None
    port: typing.Optional[int] = None
    tls: typing.Optional[bool] = None
    use_federation_truststore: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useFederationTruststore"),
        pydantic.Field(alias="useFederationTruststore"),
    ] = None
    client_auth: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientAuth"), pydantic.Field(alias="clientAuth")
    ] = None
    allow_basic_auth: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowBasicAuth"), pydantic.Field(alias="allowBasicAuth")
    ] = None
    crl_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="crlFile"), pydantic.Field(alias="crlFile")
    ] = None
    name: typing.Optional[str] = None
    keystore: typing.Optional[str] = None
    keystore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystoreFile"), pydantic.Field(alias="keystoreFile")
    ] = None
    keystore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystorePass"), pydantic.Field(alias="keystorePass")
    ] = None
    truststore: typing.Optional[str] = None
    truststore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststoreFile"), pydantic.Field(alias="truststoreFile")
    ] = None
    truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePass"), pydantic.Field(alias="truststorePass")
    ] = None
    enable_admin_ui: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableAdminUI"), pydantic.Field(alias="enableAdminUI")
    ] = None
    enable_webtak: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableWebtak"), pydantic.Field(alias="enableWebtak")
    ] = None
    enable_non_admin_ui: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableNonAdminUI"), pydantic.Field(alias="enableNonAdminUI")
    ] = None
    allow_origins: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="allowOrigins"), pydantic.Field(alias="allowOrigins")
    ] = None
    allow_methods: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="allowMethods"), pydantic.Field(alias="allowMethods")
    ] = None
    allow_headers: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="allowHeaders"), pydantic.Field(alias="allowHeaders")
    ] = None
    allow_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowCredentials"), pydantic.Field(alias="allowCredentials")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
