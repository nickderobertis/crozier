

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_manager_application_configuration import KeyManagerApplicationConfiguration
from .key_manager_info_additional_properties import KeyManagerInfoAdditionalProperties
from .key_manager_info_token_type import KeyManagerInfoTokenType


class KeyManagerInfo(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    type: str
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="display name of Keymanager"),
    ] = None
    """
    display name of Keymanager
    """

    description: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    available_grant_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availableGrantTypes"),
        pydantic.Field(alias="availableGrantTypes"),
    ] = None
    token_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenEndpoint"), pydantic.Field(alias="tokenEndpoint")
    ] = None
    revoke_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="revokeEndpoint"), pydantic.Field(alias="revokeEndpoint")
    ] = None
    user_info_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userInfoEndpoint"), pydantic.Field(alias="userInfoEndpoint")
    ] = None
    enable_token_generation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableTokenGeneration"),
        pydantic.Field(alias="enableTokenGeneration"),
    ] = None
    enable_token_encryption: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableTokenEncryption"),
        pydantic.Field(alias="enableTokenEncryption"),
    ] = None
    enable_token_hashing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableTokenHashing"), pydantic.Field(alias="enableTokenHashing")
    ] = None
    enable_o_auth_app_creation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableOAuthAppCreation"),
        pydantic.Field(alias="enableOAuthAppCreation"),
    ] = None
    enable_map_o_auth_consumer_apps: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableMapOAuthConsumerApps"),
        pydantic.Field(alias="enableMapOAuthConsumerApps"),
    ] = None
    application_configuration: typing_extensions.Annotated[
        typing.Optional[typing.List[KeyManagerApplicationConfiguration]],
        FieldMetadata(alias="applicationConfiguration"),
        pydantic.Field(alias="applicationConfiguration"),
    ] = None
    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    The alias of Identity Provider.
    If the tokenType is EXCHANGED, the alias value should be inclusive in the audience values of the JWT token
    """

    additional_properties: typing_extensions.Annotated[
        typing.Optional[KeyManagerInfoAdditionalProperties],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(alias="additionalProperties"),
    ] = None
    token_type: typing_extensions.Annotated[
        typing.Optional[KeyManagerInfoTokenType],
        FieldMetadata(alias="tokenType"),
        pydantic.Field(
            alias="tokenType",
            description="The type of the tokens to be used (exchanged or without exchanged). Accepted values are EXCHANGED, DIRECT and BOTH.",
        ),
    ] = None
    """
    The type of the tokens to be used (exchanged or without exchanged). Accepted values are EXCHANGED, DIRECT and BOTH.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
