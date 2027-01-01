

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_statistics import ExperimentStatistics
from .experiment_variant_result import ExperimentVariantResult


class ExperimentResults(UniversalBaseModel):
    """
    Serializer for the full experiment results response.
    """

    feature: str
    variants: typing.List[ExperimentVariantResult]
    statistics: ExperimentStatistics

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
