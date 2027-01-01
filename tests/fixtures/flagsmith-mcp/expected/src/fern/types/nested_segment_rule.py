

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition import Condition
from .segment_rule_type_enum import SegmentRuleTypeEnum


class NestedSegmentRule(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    type: SegmentRuleTypeEnum
    conditions: typing.Optional[typing.List[Condition]] = None
    delete: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
