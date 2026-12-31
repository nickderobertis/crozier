

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HiringVersion(UniversalBaseModel):
    id: typing.Optional[int] = None
    effective_on: typing.Optional[str] = None
    employee_id: typing.Optional[int] = None
    base_compensation_amount_in_cents: typing.Optional[int] = None
    base_compensation_type: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
    end_date: typing.Optional[str] = None
    job_title: typing.Optional[str] = None
    working_hours_in_cents: typing.Optional[int] = None
    working_period_unit: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
