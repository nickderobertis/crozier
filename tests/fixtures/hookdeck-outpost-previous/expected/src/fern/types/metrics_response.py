

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metrics_data_point import MetricsDataPoint
from .metrics_metadata import MetricsMetadata


class MetricsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[MetricsDataPoint]] = pydantic.Field(default=None)
    """
    Array of aggregated data points.
    """

    metadata: typing.Optional[MetricsMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
