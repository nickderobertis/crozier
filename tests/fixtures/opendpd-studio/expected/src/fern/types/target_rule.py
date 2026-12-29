

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .target_rule_better import TargetRuleBetter


class TargetRule(UniversalBaseModel):
    """
    What 'reaching the target' means: one metric of the plan's profile against a threshold.
    """

    better: typing.Optional[TargetRuleBetter] = None
    metric: str
    threshold: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
