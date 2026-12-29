

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_governed_ringtone_task_metadata import AssistantApiCoreTypesGovernedRingtoneTaskMetadata
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider
from .assistant_api_settings_device_settings import AssistantApiSettingsDeviceSettings
from .assistant_api_timestamp import AssistantApiTimestamp
from .nlp_semantic_parsing_datetime_duration import NlpSemanticParsingDatetimeDuration
from .quality_actions_ringtone import QualityActionsRingtone
from .quality_actions_room import QualityActionsRoom
from .quality_actions_timer_status import QualityActionsTimerStatus


class QualityActionsTimer(UniversalBaseModel):
    """
    Conceptually, timers are clocks that count down from an initial duration and notify when they reach 0. In practice, as a timer is running, it holds a stable expiration time and computes the remaining duration using the current time. When a timer is paused, it holds a stable remaining duration.
    """

    creation_time: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="creationTime"),
        pydantic.Field(alias="creationTime", description="The time when this timer was created"),
    ] = None
    """
    The time when this timer was created
    """

    device: typing.Optional[AssistantApiSettingsDeviceSettings] = pydantic.Field(default=None)
    """
    Identifies the device this timer belongs to.
    """

    expire_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expireTime"),
        pydantic.Field(
            alias="expireTime",
            description="When not paused: the time the timer is (or was) scheduled to expire, in milliseconds since the Unix epoch. This should be deprecated and replaced by the expire_timer_time with DateTime type once DateTime proto includes unix timestamp (b/63636831).",
        ),
    ] = None
    """
    When not paused: the time the timer is (or was) scheduled to expire, in milliseconds since the Unix epoch. This should be deprecated and replaced by the expire_timer_time with DateTime type once DateTime proto includes unix timestamp (b/63636831).
    """

    expire_timer_time: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeDateTime"],
        FieldMetadata(alias="expireTimerTime"),
        pydantic.Field(
            alias="expireTimerTime",
            description="This is currently being only used only for the response generation when the user describe the expired datatime as a search constraint. We will used it for everything else once that for filtering once DateTime proto includes unix timestamp (b/63636831) and expire_time is deprecated.",
        ),
    ] = None
    """
    This is currently being only used only for the response generation when the user describe the expired datatime as a search constraint. We will used it for everything else once that for filtering once DateTime proto includes unix timestamp (b/63636831) and expire_time is deprecated.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string key used as an identifier to this timer, unique for a given Provider.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The label, provided by a user, associated with this timer.
    """

    last_updated: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastUpdated"),
        pydantic.Field(
            alias="lastUpdated",
            description="The time when this timer was last updated (creation, paused, resumed, etc.)",
        ),
    ] = None
    """
    The time when this timer was last updated (creation, paused, resumed, etc.)
    """

    original_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalDuration"),
        pydantic.Field(
            alias="originalDuration", description="The duration of the timer when it was started, in milliseconds."
        ),
    ] = None
    """
    The duration of the timer when it was started, in milliseconds.
    """

    original_timer_duration: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDuration],
        FieldMetadata(alias="originalTimerDuration"),
        pydantic.Field(
            alias="originalTimerDuration",
            description="The duration set for the timer. The DateTimeModifier field is ignored. This field is currently only experimental until we switch the Dialog code and gramnar to the new format.",
        ),
    ] = None
    """
    The duration set for the timer. The DateTimeModifier field is ignored. This field is currently only experimental until we switch the Dialog code and gramnar to the new format.
    """

    provider: typing.Optional[AssistantApiCoreTypesProvider] = pydantic.Field(default=None)
    """
    The provider that owns this alarm. For Android, this includes the app that owns this alarm, where an intent should be sent to modify it.
    """

    remaining_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="remainingDuration"),
        pydantic.Field(alias="remainingDuration", description="When PAUSED: the remaining duration in milliseconds."),
    ] = None
    """
    When PAUSED: the remaining duration in milliseconds.
    """

    remaining_timer_duration: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDuration],
        FieldMetadata(alias="remainingTimerDuration"),
        pydantic.Field(
            alias="remainingTimerDuration",
            description="The duration remained for the timer. This is needed because there is no expiration date for paused timer. The DateTimeModifier field is ignored. This field is currently only experimental until we switch the Dialog code and gramnar to the new format.",
        ),
    ] = None
    """
    The duration remained for the timer. This is needed because there is no expiration date for paused timer. The DateTimeModifier field is ignored. This field is currently only experimental until we switch the Dialog code and gramnar to the new format.
    """

    ringtone: typing.Optional[QualityActionsRingtone] = pydantic.Field(default=None)
    """
    The ringtone will be played when the timer fires, it will replace the beep sound if it is not empty.
    """

    ringtone_task_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadata],
        FieldMetadata(alias="ringtoneTaskMetadata"),
        pydantic.Field(
            alias="ringtoneTaskMetadata",
            description="Ringtone Task Metadata information used to generate sound for firing the timer.",
        ),
    ] = None
    """
    Ringtone Task Metadata information used to generate sound for firing the timer.
    """

    room: typing.Optional[QualityActionsRoom] = pydantic.Field(default=None)
    """
    Contains info about the room the timer is in
    """

    status: typing.Optional[QualityActionsTimerStatus] = pydantic.Field(default=None)
    """
    The current status of the timer.
    """

    vibrate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the device will vibrate when the timer fires.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    QualityActionsTimer,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
