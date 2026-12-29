

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stats_config_difference_type import StatsConfigDifferenceType


class StatsConfig(UniversalBaseModel):
    """
    Stats Engine configuration settings
    """

    confidence_level: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence level
    """

    difference_type: typing.Optional[StatsConfigDifferenceType] = pydantic.Field(default=None)
    """
    The type of test to compare the variant to baseline
    """

    epoch_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if epoch-based statistics were used
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
