

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExperimentStatistics(UniversalBaseModel):
    """
    Serializer for statistical analysis results.
    """

    p_value: float
    significant: bool
    chance_to_win: typing.Dict[str, float]
    lift: str
    winner: typing.Optional[str] = None
    recommendation: str
    sample_size_warning: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
