

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_time import LocalTime


class WeeklySchedule(UniversalBaseModel):
    """
    Weekly schedule allows to schedule operations by day of week and time of the day
    """

    days_of_week: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="daysOfWeek"),
        pydantic.Field(alias="daysOfWeek", description="A scheduled days when operation will trigger"),
    ] = None
    """
    A scheduled days when operation will trigger
    """

    start_time_of_day: typing_extensions.Annotated[
        typing.Optional[LocalTime], FieldMetadata(alias="startTimeOfDay"), pydantic.Field(alias="startTimeOfDay")
    ] = None
    stop_time_of_day: typing_extensions.Annotated[
        typing.Optional[LocalTime], FieldMetadata(alias="stopTimeOfDay"), pydantic.Field(alias="stopTimeOfDay")
    ] = None
    time_zone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="A user's timezone"),
    ] = None
    """
    A user's timezone
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
