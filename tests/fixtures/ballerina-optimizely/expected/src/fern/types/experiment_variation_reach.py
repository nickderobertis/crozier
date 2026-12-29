

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .variation_reach import VariationReach


class ExperimentVariationReach(UniversalBaseModel):
    baseline_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Baseline count
    """

    baseline_reach: typing.Optional[float] = pydantic.Field(default=None)
    """
    Baseline reach
    """

    total_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of visitors exposed to the Experiment
    """

    treatment_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Treatment count
    """

    treatment_reach: typing.Optional[float] = pydantic.Field(default=None)
    """
    Treatment reach
    """

    variations: typing.Optional[typing.Dict[str, VariationReach]] = pydantic.Field(default=None)
    """
    A map of reach for each variation keyed by variation ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
