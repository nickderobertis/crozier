

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantDevicesPlatformProtoAlarmCapability(UniversalBaseModel):
    """
    Capability with regard to support of alarms by the client.
    """

    max_supported_alarms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSupportedAlarms"),
        pydantic.Field(
            alias="maxSupportedAlarms",
            description="Maximum number of alarms that can be created on the client. Zero or unset indicates no maximum limit.",
        ),
    ] = None
    """
    Maximum number of alarms that can be created on the client. Zero or unset indicates no maximum limit.
    """

    restrict_alarms_to_next_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="restrictAlarmsToNextDay"),
        pydantic.Field(
            alias="restrictAlarmsToNextDay",
            description="Whether the client restricts alarms to ring within the next 24 hours.",
        ),
    ] = None
    """
    Whether the client restricts alarms to ring within the next 24 hours.
    """

    supports_generic_mutations: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsGenericMutations"),
        pydantic.Field(
            alias="supportsGenericMutations",
            description="Whether the client supports mutation of any alarm attribute such as time_pattern, recurrence_pattern, etc through the MUTATE action. If this is false, MUTATE may only be used to disable or dismiss an alarm. This field is true by default for backwards-compatibility; clients which don't support mutation outside of Disable/DismissAlarm should explicitly set this to false.",
        ),
    ] = None
    """
    Whether the client supports mutation of any alarm attribute such as time_pattern, recurrence_pattern, etc through the MUTATE action. If this is false, MUTATE may only be used to disable or dismiss an alarm. This field is true by default for backwards-compatibility; clients which don't support mutation outside of Disable/DismissAlarm should explicitly set this to false.
    """

    supports_stop_action: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsStopAction"),
        pydantic.Field(
            alias="supportsStopAction",
            description="Whether the client supports the STOP alarm action. If this is false, stop actions will be represented by the MUTATE action, and the device may need to check alarm state to determine if there's a firing alarm that needs to be dismissed.",
        ),
    ] = None
    """
    Whether the client supports the STOP alarm action. If this is false, stop actions will be represented by the MUTATE action, and the device may need to check alarm state to determine if there's a firing alarm that needs to be dismissed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
