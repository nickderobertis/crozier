

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1alarm_alarm_source import GoogleAssistantEmbeddedV1AlarmAlarmSource
from .google_assistant_embedded_v1alarm_recurrence import GoogleAssistantEmbeddedV1AlarmRecurrence
from .google_assistant_embedded_v1alarm_status import GoogleAssistantEmbeddedV1AlarmStatus
from .google_type_date import GoogleTypeDate
from .google_type_time_of_day import GoogleTypeTimeOfDay


class GoogleAssistantEmbeddedV1Alarm(UniversalBaseModel):
    """
    Alarms are clocks that ring at a specified time on one or more days. The client schedules a time to ring based on the date/time pattern. When it rings, it may be rescheduled off the original time by snoozing or it may be replaced by the next occurrence.
    """

    alarm_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="alarmId"),
        pydantic.Field(
            alias="alarmId",
            description="A string key used as an identifier to this alarm. This key needs to be unique amongst all alarms on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests an alarm_id, the client can either use the suggestion or create a new unique alarm_id of its choosing.",
        ),
    ] = None
    """
    A string key used as an identifier to this alarm. This key needs to be unique amongst all alarms on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests an alarm_id, the client can either use the suggestion or create a new unique alarm_id of its choosing.
    """

    alarm_source: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1AlarmAlarmSource],
        FieldMetadata(alias="alarmSource"),
        pydantic.Field(
            alias="alarmSource",
            description="The entity that created this alarm. Note this may be different from the device that reported this alarm. In particular, this field is meant for remote alarms which have been synced to the current device by the Clock app. Synced alarms exist in each device's Clock app and can be managed by either device; this field indicates their origin.",
        ),
    ] = None
    """
    The entity that created this alarm. Note this may be different from the device that reported this alarm. In particular, this field is meant for remote alarms which have been synced to the current device by the Clock app. Synced alarms exist in each device's Clock app and can be managed by either device; this field indicates their origin.
    """

    date_pattern: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="datePattern"),
        pydantic.Field(
            alias="datePattern", description="For single alarms: the one date the alarm should next be scheduled for."
        ),
    ] = None
    """
    For single alarms: the one date the alarm should next be scheduled for.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user-provided name for this alarm.
    """

    recurrence_pattern: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1AlarmRecurrence],
        FieldMetadata(alias="recurrencePattern"),
        pydantic.Field(
            alias="recurrencePattern",
            description="For recurring alarms: a description of the dates when the alarm should recur.",
        ),
    ] = None
    """
    For recurring alarms: a description of the dates when the alarm should recur.
    """

    scheduled_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scheduledTime"),
        pydantic.Field(
            alias="scheduledTime",
            description="When SCHEDULED or SNOOZED, the absolute time the alarm will fire next. When SNOOZED, this time includes the additional time added by snoozing the alarm. When FIRING, the absolute time the alarm had been scheduled to fire. When DISABLED, this field is undefined and should be ignored.",
        ),
    ] = None
    """
    When SCHEDULED or SNOOZED, the absolute time the alarm will fire next. When SNOOZED, this time includes the additional time added by snoozing the alarm. When FIRING, the absolute time the alarm had been scheduled to fire. When DISABLED, this field is undefined and should be ignored.
    """

    status: typing.Optional[GoogleAssistantEmbeddedV1AlarmStatus] = pydantic.Field(default=None)
    """
    Describes the part of the lifecycle that an alarm is in.
    """

    time_pattern: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeOfDay],
        FieldMetadata(alias="timePattern"),
        pydantic.Field(
            alias="timePattern",
            description="The time of day the alarm should be scheduled for. This value does not change when an alarm enters the SNOOZED state; instead the scheduled_time field should be adjusted to the new alarm time.",
        ),
    ] = None
    """
    The time of day the alarm should be scheduled for. This value does not change when an alarm enters the SNOOZED state; instead the scheduled_time field should be adjusted to the new alarm time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
