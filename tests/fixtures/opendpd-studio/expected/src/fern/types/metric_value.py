

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .better_direction import BetterDirection
from .metric_status import MetricStatus


class MetricValue(UniversalBaseModel):
    """
    One formal metric. ``value`` is only present when ``status`` is ``ok``
    and is always finite; every other status carries a reason. This is how
    "null / not applicable / failed / infinite" get explicit meanings and how
    zero-filling of missing metrics is made impossible.
    """

    better: BetterDirection
    name: str
    reason: typing.Optional[str] = None
    status: typing.Optional[MetricStatus] = None
    unit: str
    value: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
