

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auth_method_configuration_types import AuthMethodConfigurationTypes
from .eap_authentication_phase2auth import EapAuthenticationPhase2Auth


class EappeapConfig(UniversalBaseModel):
    """
    configuration of authentication method eap-peap
    """

    identity: str = pydantic.Field()
    """
    identity of client or username
    """

    password: str = pydantic.Field()
    """
    password
    """

    anonymous_identity: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anonymousIdentity"),
        pydantic.Field(alias="anonymousIdentity", description="anonymousIdentity of client"),
    ] = None
    """
    anonymousIdentity of client
    """

    ca: typing.Optional[str] = pydantic.Field(default=None)
    """
    file name of ca certificate
    """

    cert: typing.Optional[str] = pydantic.Field(default=None)
    """
    file name of client certificate
    """

    private_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateKey"),
        pydantic.Field(alias="privateKey", description="file name of client private key"),
    ] = None
    """
    file name of client private key
    """

    private_key_password: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateKeyPassword"),
        pydantic.Field(alias="privateKeyPassword", description="password of client private key"),
    ] = None
    """
    password of client private key
    """

    phase2auth: typing_extensions.Annotated[
        typing.Optional[EapAuthenticationPhase2Auth],
        FieldMetadata(alias="phase2Auth"),
        pydantic.Field(alias="phase2Auth"),
    ] = None
    config_type: typing_extensions.Annotated[
        typing.Optional[AuthMethodConfigurationTypes],
        FieldMetadata(alias="configType"),
        pydantic.Field(alias="configType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
