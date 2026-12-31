

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MetricsDataPoint(UniversalBaseModel):
    time_bucket: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start of the time bucket. Absent when no granularity is specified.
    """

    dimensions: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Dimension values for this data point. Empty object when no dimensions are requested.
    """

    metrics: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Requested measure values for this data point.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
