

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EmployeeProbationPeriod(UniversalBaseModel):
    end_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date that the employee ended their probation period at the company.
    """

    start_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date that the employee started their probation period at the company.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
