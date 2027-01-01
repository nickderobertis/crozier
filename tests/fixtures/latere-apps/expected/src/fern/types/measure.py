

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .measure_ground import MeasureGround


class Measure(UniversalBaseModel):
    explanation: str
    ground: MeasureGround
    reason: str = pydantic.Field()
    """
    A reason of the decisions, or `removal_order`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
