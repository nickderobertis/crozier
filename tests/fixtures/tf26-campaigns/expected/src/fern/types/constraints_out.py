

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bank_limits_out import BankLimitsOut
from .intersection_out import IntersectionOut
from .unavailable_out import UnavailableOut


class ConstraintsOut(UniversalBaseModel):
    category: str
    family: str
    banks: typing.Optional[typing.List[BankLimitsOut]] = None
    unavailable: typing.Optional[typing.List[UnavailableOut]] = None
    intersection: IntersectionOut

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
