

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .timeseries_datapoint import TimeseriesDatapoint
from .variant_timeseries_level import VariantTimeseriesLevel


class VariantTimeseries(UniversalBaseModel):
    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Experiment this entity contains results for (if applicable)
    """

    is_baseline: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates that this variant is the baseline that all other entities will be compared against. Also referred to as the 'Control' or 'Control Group'
    """

    level: typing.Optional[VariantTimeseriesLevel] = pydantic.Field(default=None)
    """
    The level of entity that this variant represents
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the variant
    """

    timeseries: typing.Optional[typing.List[TimeseriesDatapoint]] = pydantic.Field(default=None)
    """
    The results time series data points
    """

    variation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the variation this entity contains results for (if applicable)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
