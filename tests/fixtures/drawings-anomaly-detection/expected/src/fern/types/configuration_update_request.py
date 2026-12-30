

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .age_grouping_strategy import AgeGroupingStrategy


class ConfigurationUpdateRequest(UniversalBaseModel):
    """
    Request model for updating system configuration.
    """

    age_grouping_strategy: typing.Optional[AgeGroupingStrategy] = None
    max_age_group_span: typing.Optional[float] = None
    min_samples_per_group: typing.Optional[int] = None
    threshold_percentile: typing.Optional[float] = pydantic.Field(default=None)
    """
    Percentile for threshold calculation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
