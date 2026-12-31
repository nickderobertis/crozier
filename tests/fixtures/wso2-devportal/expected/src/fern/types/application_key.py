

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_key_additional_properties import ApplicationKeyAdditionalProperties
from .application_key_key_type import ApplicationKeyKeyType
from .application_key_mode import ApplicationKeyMode
from .application_token import ApplicationToken


class ApplicationKey(UniversalBaseModel):
    key_mapping_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyMappingId"),
        pydantic.Field(alias="keyMappingId", description="Key Manager Mapping UUID"),
    ] = None
    """
    Key Manager Mapping UUID
    """

    key_manager: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyManager"),
        pydantic.Field(alias="keyManager", description="Key Manager Name"),
    ] = None
    """
    Key Manager Name
    """

    consumer_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consumerKey"),
        pydantic.Field(alias="consumerKey", description="Consumer key of the application"),
    ] = None
    """
    Consumer key of the application
    """

    consumer_secret: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consumerSecret"),
        pydantic.Field(alias="consumerSecret", description="Consumer secret of the application"),
    ] = None
    """
    Consumer secret of the application
    """

    supported_grant_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportedGrantTypes"),
        pydantic.Field(
            alias="supportedGrantTypes", description="The grant types that are supported by the application"
        ),
    ] = None
    """
    The grant types that are supported by the application
    """

    callback_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="callbackUrl"),
        pydantic.Field(alias="callbackUrl", description="Callback URL"),
    ] = None
    """
    Callback URL
    """

    key_state: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyState"),
        pydantic.Field(alias="keyState", description="Describes the state of the key generation."),
    ] = None
    """
    Describes the state of the key generation.
    """

    key_type: typing_extensions.Annotated[
        typing.Optional[ApplicationKeyKeyType],
        FieldMetadata(alias="keyType"),
        pydantic.Field(alias="keyType", description="Describes to which endpoint the key belongs"),
    ] = None
    """
    Describes to which endpoint the key belongs
    """

    mode: typing.Optional[ApplicationKeyMode] = pydantic.Field(default=None)
    """
    Describe the which mode Application Mapped.
    """

    group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupId"),
        pydantic.Field(alias="groupId", description="Application group id (if any)."),
    ] = None
    """
    Application group id (if any).
    """

    token: typing.Optional[ApplicationToken] = None
    additional_properties: typing_extensions.Annotated[
        typing.Optional[ApplicationKeyAdditionalProperties],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(alias="additionalProperties", description="additionalProperties (if any)."),
    ] = None
    """
    additionalProperties (if any).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
