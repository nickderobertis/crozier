

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .datapoint import Datapoint
from .variant_results_level import VariantResultsLevel


class VariantResults(UniversalBaseModel):
    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Experiment this entity contains results for (if applicable)
    """

    is_baseline: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates that this variant is the baseline that all other entities will be compared against. Also referred to as the 'Control' or 'Control Group'
    """

    level: typing.Optional[VariantResultsLevel] = pydantic.Field(default=None)
    """
    The level of entity that this variant represents
    """

    lift: typing.Optional[Datapoint] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the variant
    """

    rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the metric after dividing the numerator value over the denominator value
    """

    samples: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the denominator
    """

    total_increase: typing.Optional[Datapoint] = None
    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of the numerator
    """

    variance: typing.Optional[float] = pydantic.Field(default=None)
    """
    The variance of the metric value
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
