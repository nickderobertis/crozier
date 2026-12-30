

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_downtime_period_start_day import AssistantApiSettingsDowntimePeriodStartDay
from .google_type_time_of_day import GoogleTypeTimeOfDay


class AssistantApiSettingsDowntimePeriod(UniversalBaseModel):
    """
    Specifies a period of up to 24 hours when downtime should be enabled, starting at certain time on a certain day of the week, and ending at a later time on either that day or the following day.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if downtime should be enabled during this period.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeOfDay],
        FieldMetadata(alias="endTime"),
        pydantic.Field(
            alias="endTime",
            description="Time of day that this downtime period should end. Required. If end_time > start_time, end_time is relative to start_day. Otherwise, end_time is relative to the day after start_day. For example, start_day: MONDAY, start_time: 9 p.m., end_time: 6 a.m. means that the downtime period starts at 9 p.m. on Monday and ends at 6 a.m. on Tuesday.",
        ),
    ] = None
    """
    Time of day that this downtime period should end. Required. If end_time > start_time, end_time is relative to start_day. Otherwise, end_time is relative to the day after start_day. For example, start_day: MONDAY, start_time: 9 p.m., end_time: 6 a.m. means that the downtime period starts at 9 p.m. on Monday and ends at 6 a.m. on Tuesday.
    """

    start_day: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDowntimePeriodStartDay],
        FieldMetadata(alias="startDay"),
        pydantic.Field(alias="startDay", description="The day of the week when this downtime period starts. Required."),
    ] = None
    """
    The day of the week when this downtime period starts. Required.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeOfDay],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Time of day that this downtime period should start. Required."),
    ] = None
    """
    Time of day that this downtime period should start. Required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
