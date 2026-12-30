

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsReauthTrustedDeviceSettingsTrustSettings(UniversalBaseModel):
    """
    Next id: 6
    """

    never_ask_again: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="neverAskAgain"),
        pydantic.Field(alias="neverAskAgain", description="If true, don't ask user to trust this device again."),
    ] = None
    """
    If true, don't ask user to trust this device again.
    """

    never_ask_expiration_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="neverAskExpirationTimestamp"),
        pydantic.Field(
            alias="neverAskExpirationTimestamp",
            description='DEPRECATED: Use never_ask_again instead. Expiration timestamp of "never ask again" status. If this field is set and is later than current timestamp, we should NOT ask the user whether they\'d like to trust this device.',
        ),
    ] = None
    """
    DEPRECATED: Use never_ask_again instead. Expiration timestamp of "never ask again" status. If this field is set and is later than current timestamp, we should NOT ask the user whether they'd like to trust this device.
    """

    trust_device_expiration_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trustDeviceExpirationTimestamp"),
        pydantic.Field(
            alias="trustDeviceExpirationTimestamp",
            description='Expiration timestamp of "trusted" status. If this field is set and is later than current timestamp, we can consider this device to be trusted.',
        ),
    ] = None
    """
    Expiration timestamp of "trusted" status. If this field is set and is later than current timestamp, we can consider this device to be trusted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
