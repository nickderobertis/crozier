

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExperimentMetricConclusion(UniversalBaseModel):
    """
    Experiment metric conclusion.
    """

    loser: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the variation that has reached statistical significance and has performed worse than all other variations.
    """

    winner: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the variation that has reached statistical significance and has performed better than all other variations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
