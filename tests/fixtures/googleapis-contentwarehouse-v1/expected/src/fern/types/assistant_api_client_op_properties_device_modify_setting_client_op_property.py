

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_client_op_properties_device_modify_setting_client_op_property_supported_settings_item import (
    AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem,
)


class AssistantApiClientOpPropertiesDeviceModifySettingClientOpProperty(UniversalBaseModel):
    """
    The properties of the client op device.MODIFY_SETTING. This proto is stored in the SupportedClientOp proto.
    """

    skip_android_and_gsa_version_check: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipAndroidAndGsaVersionCheck"),
        pydantic.Field(
            alias="skipAndroidAndGsaVersionCheck",
            description="Additional specific setting capabilities. This boolean is used to indicate whether we want to skip the Android and GSA version check in CheckSettingSchemaAndMaybeGetUris() from assistant/vertical/device/fulfillment/utils/setting_utils.h. Consider setting this field to true if your device is neither Android or GSA (especially when the UserAgent string of your device's TaskRequest will not contain a valid/up-to-date Android/GSA version).",
        ),
    ] = None
    """
    Additional specific setting capabilities. This boolean is used to indicate whether we want to skip the Android and GSA version check in CheckSettingSchemaAndMaybeGetUris() from assistant/vertical/device/fulfillment/utils/setting_utils.h. Consider setting this field to true if your device is neither Android or GSA (especially when the UserAgent string of your device's TaskRequest will not contain a valid/up-to-date Android/GSA version).
    """

    supported_settings: typing_extensions.Annotated[
        typing.Optional[
            typing.List[AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem]
        ],
        FieldMetadata(alias="supportedSettings"),
        pydantic.Field(
            alias="supportedSettings",
            description="Uses DeviceSetting enum which corresponds to setting_id. This indicates which specific settings are supported by client. An empty list implies all settings are supported.",
        ),
    ] = None
    """
    Uses DeviceSetting enum which corresponds to setting_id. This indicates which specific settings are supported by client. An empty list implies all settings are supported.
    """

    supports_do_not_disturb_with_duration: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsDoNotDisturbWithDuration"),
        pydantic.Field(
            alias="supportsDoNotDisturbWithDuration",
            description="Additional specific setting capabilities. This boolean is used to indicate if do not disturb with duration is supported through device.MODIFY_SETTING clientop on a client or not.",
        ),
    ] = None
    """
    Additional specific setting capabilities. This boolean is used to indicate if do not disturb with duration is supported through device.MODIFY_SETTING clientop on a client or not.
    """

    supports_mute_unmute: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsMuteUnmute"),
        pydantic.Field(
            alias="supportsMuteUnmute",
            description="Additional specific setting capabilities. This boolean is used to indicate if new unmute logic is enabled on a client or not.",
        ),
    ] = None
    """
    Additional specific setting capabilities. This boolean is used to indicate if new unmute logic is enabled on a client or not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
