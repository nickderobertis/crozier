

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leave_period_status import LeavePeriodStatus


class LeavePeriod(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leave period name (e.g., 2024, 2024-2025)
    """

    date_start: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Period start date
    """

    date_end: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Period end date
    """

    status: typing.Optional[LeavePeriodStatus] = pydantic.Field(default=None)
    """
    Period status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
