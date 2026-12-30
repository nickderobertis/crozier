

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_device_action_capability_built_in_intent_mode import (
    AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode,
)
from .assistant_devices_platform_proto_device_action_capability_custom_intent_mode import (
    AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode,
)
from .assistant_devices_platform_proto_execution_config import AssistantDevicesPlatformProtoExecutionConfig
from .assistant_devices_platform_proto_inlined_action_capability import (
    AssistantDevicesPlatformProtoInlinedActionCapability,
)
from .assistant_devices_platform_proto_intent import AssistantDevicesPlatformProtoIntent
from .assistant_devices_platform_proto_provided_data import AssistantDevicesPlatformProtoProvidedData
from .assistant_devices_platform_proto_understanding_config import AssistantDevicesPlatformProtoUnderstandingConfig


class AssistantDevicesPlatformProtoDeviceActionCapability(UniversalBaseModel):
    """
    This capability represents device action needed capability. Next ID: 10
    """

    assistant_device_in_room_opt_out: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="assistantDeviceInRoomOptOut"),
        pydantic.Field(
            alias="assistantDeviceInRoomOptOut",
            description="Integrate your device with Google's Smart Home solution by putting your device into Google's Home Graph, a database that stores and provides contextual data about the home and its devices. For example, Home Graph can store the concept of a living room that contains multiple types of devices, when you say \"turn on the light\" to a device, if you have light in the living room, that light will be turned on.",
        ),
    ] = None
    """
    Integrate your device with Google's Smart Home solution by putting your device into Google's Home Graph, a database that stores and provides contextual data about the home and its devices. For example, Home Graph can store the concept of a living room that contains multiple types of devices, when you say "turn on the light" to a device, if you have light in the living room, that light will be turned on.
    """

    built_in_intent_mode: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode],
        FieldMetadata(alias="builtInIntentMode"),
        pydantic.Field(
            alias="builtInIntentMode",
            description="Specifies behavior for built-in device actions for this device model. If not specified, defaults to ENABLE_CONFIGURED_INTENTS_ONLY.",
        ),
    ] = None
    """
    Specifies behavior for built-in device actions for this device model. If not specified, defaults to ENABLE_CONFIGURED_INTENTS_ONLY.
    """

    custom_intent_mode: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode],
        FieldMetadata(alias="customIntentMode"),
        pydantic.Field(
            alias="customIntentMode",
            description="Specifies which custom device actions should be enabled for this device model. This will only affect the behavior of intents corresponding to those from the Action Package of this project. If not specified, defaults to ENABLE_ALL.",
        ),
    ] = None
    """
    Specifies which custom device actions should be enabled for this device model. This will only affect the behavior of intents corresponding to those from the Action Package of this project. If not specified, defaults to ENABLE_ALL.
    """

    default_execution_config: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoExecutionConfig],
        FieldMetadata(alias="defaultExecutionConfig"),
        pydantic.Field(
            alias="defaultExecutionConfig",
            description="Default instructions for routing of any Intent. The data here could be overridden for specific Intents if provided directly in the 'intents' field.",
        ),
    ] = None
    """
    Default instructions for routing of any Intent. The data here could be overridden for specific Intents if provided directly in the 'intents' field.
    """

    inlined_action_capability: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoInlinedActionCapability],
        FieldMetadata(alias="inlinedActionCapability"),
        pydantic.Field(
            alias="inlinedActionCapability",
            description="Specifies capabilities for device actions that are inlined in the google.assistant.embedded.v1.DeviceAction message.",
        ),
    ] = None
    """
    Specifies capabilities for device actions that are inlined in the google.assistant.embedded.v1.DeviceAction message.
    """

    intents: typing.Optional[typing.List[AssistantDevicesPlatformProtoIntent]] = pydantic.Field(default=None)
    """
    Intent configurations. Built-in and custom intents may be configured here. Note that built-in intents will always behave with IntentMode of ENABLE_CONFIGURED_INTENTS_ONLY. The IntentMode for custom intents can be changed using the custom_intent_mode. To configure an intent, list it here with its intent name, e.g. "MY_CUSTOM_INTENT", "google.assistant.car.model.capabilities.AC_TEMPERATURE".
    """

    provided_data: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantDevicesPlatformProtoProvidedData]],
        FieldMetadata(alias="providedData"),
        pydantic.Field(
            alias="providedData",
            description="Provided data which augments the device action capabilities. Some built-in intents may require additional configuration to be provided. One example could be the list of channels available for the `action.intent.SelectChannel` intent.",
        ),
    ] = None
    """
    Provided data which augments the device action capabilities. Some built-in intents may require additional configuration to be provided. One example could be the list of channels available for the `action.intent.SelectChannel` intent.
    """

    traits: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of built-in traits such as "action.devices.traits.OnOff" See java/com/google/home/graph/service/config/protoconf.pi As of Nov. 2017, we also support custom traits for EAP users. We'll eventually disable custom traits once custom actions are in place.
    """

    understanding_config: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoUnderstandingConfig],
        FieldMetadata(alias="understandingConfig"),
        pydantic.Field(
            alias="understandingConfig",
            description="Specifies the format how Google routes queries to 3P cloud. By default, this field is unset, all partners should get shallow NLU. This is needed *ONLY* for specific partners for strong business reasons.",
        ),
    ] = None
    """
    Specifies the format how Google routes queries to 3P cloud. By default, this field is unset, all partners should get shallow NLU. This is needed *ONLY* for specific partners for strong business reasons.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
