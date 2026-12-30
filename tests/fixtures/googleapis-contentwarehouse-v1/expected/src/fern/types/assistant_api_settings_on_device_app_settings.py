

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_carrier_call_device_settings import AssistantApiSettingsCarrierCallDeviceSettings
from .assistant_api_settings_duo_call_device_settings import AssistantApiSettingsDuoCallDeviceSettings


class AssistantApiSettingsOnDeviceAppSettings(UniversalBaseModel):
    carrier_call_device_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsCarrierCallDeviceSettings],
        FieldMetadata(alias="carrierCallDeviceSettings"),
        pydantic.Field(alias="carrierCallDeviceSettings", description="On device carrier call related settings."),
    ] = None
    """
    On device carrier call related settings.
    """

    duo_call_device_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDuoCallDeviceSettings],
        FieldMetadata(alias="duoCallDeviceSettings"),
        pydantic.Field(alias="duoCallDeviceSettings", description="On device duo call related settings."),
    ] = None
    """
    On device duo call related settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
