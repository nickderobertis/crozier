

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_accessory_v1device_state_installed_apps_state import (
    GoogleAssistantAccessoryV1DeviceStateInstalledAppsState,
)
from .google_assistant_accessory_v1device_state_unavailable_settings_item import (
    GoogleAssistantAccessoryV1DeviceStateUnavailableSettingsItem,
)
from .google_assistant_embedded_v1alarms import GoogleAssistantEmbeddedV1Alarms
from .google_assistant_embedded_v1fitness_activities import GoogleAssistantEmbeddedV1FitnessActivities
from .google_assistant_embedded_v1timers import GoogleAssistantEmbeddedV1Timers
from .google_type_time_zone import GoogleTypeTimeZone


class GoogleAssistantAccessoryV1DeviceState(UniversalBaseModel):
    """
    Information about the state of the device. This contains any state that Assistant may need to know about in order to fulfill requests, for example which timers and alarms are set. Next ID: 13
    """

    alarm_state: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1Alarms],
        FieldMetadata(alias="alarmState"),
        pydantic.Field(
            alias="alarmState",
            description="*Optional* Information about on-device alarms. For devices that support alarms, all on-device alarms must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.",
        ),
    ] = None
    """
    *Optional* Information about on-device alarms. For devices that support alarms, all on-device alarms must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.
    """

    context_params: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contextParams"),
        pydantic.Field(
            alias="contextParams",
            description="Other context params to be sent to Assistant. This is a assistant.embedded.v1.ContextParams message in serialized binary proto format.",
        ),
    ] = None
    """
    Other context params to be sent to Assistant. This is a assistant.embedded.v1.ContextParams message in serialized binary proto format.
    """

    device_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceTime"),
        pydantic.Field(
            alias="deviceTime",
            description="A timestamp of the current device time when the request was made. This field is required if your device supports alarms or timers. This ensures that requests are fulfilled relative to the current device time and regardless of any clock skew between the client and the server.",
        ),
    ] = None
    """
    A timestamp of the current device time when the request was made. This field is required if your device supports alarms or timers. This ensures that requests are fulfilled relative to the current device time and regardless of any clock skew between the client and the server.
    """

    device_time_zone: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeZone],
        FieldMetadata(alias="deviceTimeZone"),
        pydantic.Field(
            alias="deviceTimeZone",
            description="The time zone where the device is currently located. This helps the Assistant answer time-related queries relative to the device's time zone. Generally speaking, mobile devices that support alarms or timers should supply device_time_zone. This field is required if your device supports alarms or timers and the device's location cannot reliably be determined. (See the comment above google.assistant.embedded.v1.DeviceLocation for a description of how the device's location is determined.) If the time zone cannot be determined, some queries for creating or modifying timers or alarms may fail with a generic error such as, \"Sorry, I don't know how to help with that.\"",
        ),
    ] = None
    """
    The time zone where the device is currently located. This helps the Assistant answer time-related queries relative to the device's time zone. Generally speaking, mobile devices that support alarms or timers should supply device_time_zone. This field is required if your device supports alarms or timers and the device's location cannot reliably be determined. (See the comment above google.assistant.embedded.v1.DeviceLocation for a description of how the device's location is determined.) If the time zone cannot be determined, some queries for creating or modifying timers or alarms may fail with a generic error such as, "Sorry, I don't know how to help with that."
    """

    do_not_disturb: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="doNotDisturb"),
        pydantic.Field(alias="doNotDisturb", description="Indicate whether do not disturb mode is turned on."),
    ] = None
    """
    Indicate whether do not disturb mode is turned on.
    """

    fitness_activities_state: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1FitnessActivities],
        FieldMetadata(alias="fitnessActivitiesState"),
        pydantic.Field(
            alias="fitnessActivitiesState",
            description="Information about on-device fitness activities. For devices that support fitness activities, all on-device fitness activities must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.",
        ),
    ] = None
    """
    Information about on-device fitness activities. For devices that support fitness activities, all on-device fitness activities must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.
    """

    installed_apps: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1DeviceStateInstalledAppsState],
        FieldMetadata(alias="installedApps"),
        pydantic.Field(alias="installedApps", description="Information about apps currently installed on device."),
    ] = None
    """
    Information about apps currently installed on device.
    """

    installed_apps_zlib: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="installedAppsZlib"),
        pydantic.Field(
            alias="installedAppsZlib",
            description="This contains a zlib-compressed binary-encoded `InstalledAppsState` proto message.",
        ),
    ] = None
    """
    This contains a zlib-compressed binary-encoded `InstalledAppsState` proto message.
    """

    timer_state: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1Timers],
        FieldMetadata(alias="timerState"),
        pydantic.Field(
            alias="timerState",
            description="*Optional* Information about on-device timers. For devices that support timers, all on-device timers must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.",
        ),
    ] = None
    """
    *Optional* Information about on-device timers. For devices that support timers, all on-device timers must be sent up with the DeviceState in order for Assistant Server to be able to perform operations on them.
    """

    unavailable_settings: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleAssistantAccessoryV1DeviceStateUnavailableSettingsItem]],
        FieldMetadata(alias="unavailableSettings"),
        pydantic.Field(
            alias="unavailableSettings",
            description="This indicates which specific settings are currently unavailable for modification, despite being listed as a supported setting. Assistant can use this field to trigger unavailability messages, rather than claiming that a setting is entirely unsupported on device.",
        ),
    ] = None
    """
    This indicates which specific settings are currently unavailable for modification, despite being listed as a supported setting. Assistant can use this field to trigger unavailability messages, rather than claiming that a setting is entirely unsupported on device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
