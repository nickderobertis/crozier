

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1timer_status import GoogleAssistantEmbeddedV1TimerStatus


class GoogleAssistantEmbeddedV1Timer(UniversalBaseModel):
    """
    Conceptually, timers are clocks that count down from an initial duration and ring when they reach 0. In practice, as a timer is running, it holds a stable expiration time and computes the remaining duration using the current time. When a timer is paused, it holds a stable remaining duration.
    """

    expire_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expireTime"),
        pydantic.Field(
            alias="expireTime",
            description="The time the timer is scheduled to expire. google.protobuf.Timestamp is a Unix epoch time with a granularity of 1 nanosecond.",
        ),
    ] = None
    """
    The time the timer is scheduled to expire. google.protobuf.Timestamp is a Unix epoch time with a granularity of 1 nanosecond.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user-provided name for this timer.
    """

    original_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalDuration"),
        pydantic.Field(
            alias="originalDuration",
            description="The duration of the timer when it was started. For the ADD_TIME action, this field contains the amount of time to add to the timer with the given timer_id.",
        ),
    ] = None
    """
    The duration of the timer when it was started. For the ADD_TIME action, this field contains the amount of time to add to the timer with the given timer_id.
    """

    remaining_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="remainingDuration"),
        pydantic.Field(alias="remainingDuration", description="The remaining duration for the timer."),
    ] = None
    """
    The remaining duration for the timer.
    """

    status: typing.Optional[GoogleAssistantEmbeddedV1TimerStatus] = pydantic.Field(default=None)
    """
    Describes the part of the lifecycle a timer is in.
    """

    timer_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timerId"),
        pydantic.Field(
            alias="timerId",
            description="A string key used as an identifier to this timer. This key needs to be unique amongst all timers on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests a timer_id, the client can either use the suggestion or create a new unique timer_id of its choosing.",
        ),
    ] = None
    """
    A string key used as an identifier to this timer. This key needs to be unique amongst all timers on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests a timer_id, the client can either use the suggestion or create a new unique timer_id of its choosing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
