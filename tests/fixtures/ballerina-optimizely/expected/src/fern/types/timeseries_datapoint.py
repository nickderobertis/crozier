

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .datapoint import Datapoint


class TimeseriesDatapoint(UniversalBaseModel):
    lift: typing.Optional[Datapoint] = None
    rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the metric after dividing the numerator value over the denominator value
    """

    samples: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the denominator
    """

    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time of this data point formatted in ISO 8601
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the numerator
    """

    variance: typing.Optional[float] = pydantic.Field(default=None)
    """
    The variance of the metric value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
