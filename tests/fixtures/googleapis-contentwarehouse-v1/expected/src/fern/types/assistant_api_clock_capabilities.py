

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider
from .assistant_api_duration import AssistantApiDuration


class AssistantApiClockCapabilities(UniversalBaseModel):
    """
    Used to describe clock capabilities of the device (for example, capabilities related to maximum number of supported alarms and timers that can be created on the device). Fields may be populated by clients or be backfilled by SAL (in case of Timon, for example).
    """

    max_supported_alarms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSupportedAlarms"),
        pydantic.Field(
            alias="maxSupportedAlarms", description="Maximum number of alarms that can be created on the client."
        ),
    ] = None
    """
    Maximum number of alarms that can be created on the client.
    """

    max_supported_extended_timer_duration: typing_extensions.Annotated[
        typing.Optional[AssistantApiDuration],
        FieldMetadata(alias="maxSupportedExtendedTimerDuration"),
        pydantic.Field(
            alias="maxSupportedExtendedTimerDuration",
            description="Maximum extended timer duration supported by the client. The extended timer duration is the total start-to-finish duration after an AddTimeToTimer operation. E.g. if a user sets a timer for 30 minutes, and later adds 10 minutes, the extended duration is 40 minutes.",
        ),
    ] = None
    """
    Maximum extended timer duration supported by the client. The extended timer duration is the total start-to-finish duration after an AddTimeToTimer operation. E.g. if a user sets a timer for 30 minutes, and later adds 10 minutes, the extended duration is 40 minutes.
    """

    max_supported_timer_duration: typing_extensions.Annotated[
        typing.Optional[AssistantApiDuration],
        FieldMetadata(alias="maxSupportedTimerDuration"),
        pydantic.Field(
            alias="maxSupportedTimerDuration",
            description="Maximum duration of timers that can be created on the client.",
        ),
    ] = None
    """
    Maximum duration of timers that can be created on the client.
    """

    max_supported_timers: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSupportedTimers"),
        pydantic.Field(
            alias="maxSupportedTimers", description="Maximum number of timers that can be created on the client."
        ),
    ] = None
    """
    Maximum number of timers that can be created on the client.
    """

    preferred_stopwatch_provider: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesProvider],
        FieldMetadata(alias="preferredStopwatchProvider"),
        pydantic.Field(
            alias="preferredStopwatchProvider",
            description="The preferred provider to use for stopwatch related functionality.",
        ),
    ] = None
    """
    The preferred provider to use for stopwatch related functionality.
    """

    restrict_alarms_to_next24h: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="restrictAlarmsToNext24h"),
        pydantic.Field(
            alias="restrictAlarmsToNext24h",
            description="Whether the client restricts alarms to ring within the next 24 hours.",
        ),
    ] = None
    """
    Whether the client restricts alarms to ring within the next 24 hours.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
