

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shift_location_type import ShiftLocationType


class Shift(UniversalBaseModel):
    id: typing.Optional[int] = None
    day: typing.Optional[int] = None
    month: typing.Optional[int] = None
    year: typing.Optional[int] = None
    clock_in: typing.Optional[str] = None
    clock_out: typing.Optional[str] = None
    employee_id: typing.Optional[int] = None
    observations: typing.Optional[str] = None
    location_type: typing.Optional[ShiftLocationType] = None
    in_location_latitude: typing.Optional[float] = None
    in_location_longitude: typing.Optional[float] = None
    in_location_accuracy: typing.Optional[float] = None
    out_location_latitude: typing.Optional[float] = None
    out_location_longitude: typing.Optional[float] = None
    out_location_accuracy: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
