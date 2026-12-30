

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rate_period import RatePeriod


class QueueConfig(UniversalBaseModel):
    """
    Configuration for a task queue.
    """

    name: str
    max_concurrent: typing.Optional[int] = None
    rate_numerator: typing.Optional[int] = None
    rate_denominator: typing.Optional[int] = None
    rate_period: typing.Optional[RatePeriod] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
