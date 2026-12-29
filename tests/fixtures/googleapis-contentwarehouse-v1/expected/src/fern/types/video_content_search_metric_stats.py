

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VideoContentSearchMetricStats(UniversalBaseModel):
    """
    Median, mean and standard deviation of a feature value.
    """

    max: typing.Optional[float] = None
    mean: typing.Optional[float] = None
    median: typing.Optional[float] = None
    min: typing.Optional[float] = None
    stddev: typing.Optional[float] = None
    sum: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
