

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudMlV1MeasurementMetric(UniversalBaseModel):
    """
    A message representing a metric in the measurement.
    """

    metric: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. Metric name.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    Required. The value for this metric.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
