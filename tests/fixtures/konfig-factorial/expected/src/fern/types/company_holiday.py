

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .company_holiday_half_day import CompanyHolidayHalfDay


class CompanyHoliday(UniversalBaseModel):
    id: typing.Optional[int] = None
    summary: typing.Optional[str] = None
    description: typing.Optional[str] = None
    date: typing.Optional[str] = None
    half_day: typing.Optional[CompanyHolidayHalfDay] = None
    location_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
