

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .day import Day
from .day_with_prescriptions_prescriptions_item import DayWithPrescriptionsPrescriptionsItem


class DayWithPrescriptions(Day):
    prescriptions: typing.Optional[typing.List[DayWithPrescriptionsPrescriptionsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
