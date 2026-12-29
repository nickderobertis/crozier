

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_duo_call_device_settings_state import AssistantApiSettingsDuoCallDeviceSettingsState


class AssistantApiSettingsDuoCallDeviceSettings(UniversalBaseModel):
    """
    Duo related call settings on the device. Next ID: 5
    """

    allow_knock_knock: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowKnockKnock"),
        pydantic.Field(
            alias="allowKnockKnock", description="True if Duo Knock Kncok feature is enabled on the device."
        ),
    ] = None
    """
    True if Duo Knock Kncok feature is enabled on the device.
    """

    should_be_linked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldBeLinked"),
        pydantic.Field(
            alias="shouldBeLinked",
            description="Boolean indicating if user has explicitly marked this device to be linked or not. This bit is used in case where unexpected errors occur and we have to check for account/device status and mark the device linked after verification.",
        ),
    ] = None
    """
    Boolean indicating if user has explicitly marked this device to be linked or not. This bit is used in case where unexpected errors occur and we have to check for account/device status and mark the device linked after verification.
    """

    state: typing.Optional[AssistantApiSettingsDuoCallDeviceSettingsState] = pydantic.Field(default=None)
    """
    The call state of the device (i.e. whether a Duo call account has been setup on the device).
    """

    talkback_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="talkbackEnabled"),
        pydantic.Field(
            alias="talkbackEnabled",
            description="Client device settings: settings which are populated by client to give to duocore. TalkBack is an accessibility service that helps blind and vision-impaired users interact with their devices. Indicates whether talkback is enabled for the device. Note: this is per device settings currently filled by client for all users.",
        ),
    ] = None
    """
    Client device settings: settings which are populated by client to give to duocore. TalkBack is an accessibility service that helps blind and vision-impaired users interact with their devices. Indicates whether talkback is enabled for the device. Note: this is per device settings currently filled by client for all users.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
