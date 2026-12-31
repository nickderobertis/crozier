

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attendance_half_day import AttendanceHalfDay
from .attendance_location_type import AttendanceLocationType


class Attendance(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    clock_in: typing.Optional[str] = None
    clock_out: typing.Optional[str] = None
    observations: typing.Optional[str] = None
    location_type: typing.Optional[AttendanceLocationType] = None
    half_day: typing.Optional[AttendanceHalfDay] = None
    in_location_latitude: typing.Optional[float] = None
    in_location_longitude: typing.Optional[float] = None
    in_location_accuracy: typing.Optional[float] = None
    out_location_latitude: typing.Optional[float] = None
    out_location_longitude: typing.Optional[float] = None
    out_location_accuracy: typing.Optional[float] = None
    workable: typing.Optional[bool] = None
    automatic_clock_in: typing.Optional[bool] = None
    automatic_clock_out: typing.Optional[bool] = None
    time_settings_break_configuration_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
