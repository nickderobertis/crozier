

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnterpriseTopazSidekickTimeSlot(UniversalBaseModel):
    """
    Slot of time.
    """

    end_time_day: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeDay"),
        pydantic.Field(alias="endTimeDay", description="Day end time at the user's timezone."),
    ] = None
    """
    Day end time at the user's timezone.
    """

    end_time_hour_and_minute: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeHourAndMinute"),
        pydantic.Field(
            alias="endTimeHourAndMinute", description="Hour and minute of the end time at the user's timezone."
        ),
    ] = None
    """
    Hour and minute of the end time at the user's timezone.
    """

    end_time_in_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeInMillis"),
        pydantic.Field(alias="endTimeInMillis", description="End time in milliseconds."),
    ] = None
    """
    End time in milliseconds.
    """

    start_time_day: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeDay"),
        pydantic.Field(alias="startTimeDay", description="Day start time at user's timezone."),
    ] = None
    """
    Day start time at user's timezone.
    """

    start_time_hour_and_minute: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeHourAndMinute"),
        pydantic.Field(
            alias="startTimeHourAndMinute", description="Hour and minute of the start time at the user's timezone."
        ),
    ] = None
    """
    Hour and minute of the start time at the user's timezone.
    """

    start_time_in_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeInMillis"),
        pydantic.Field(alias="startTimeInMillis", description="Start time in milliseconds."),
    ] = None
    """
    Start time in milliseconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
