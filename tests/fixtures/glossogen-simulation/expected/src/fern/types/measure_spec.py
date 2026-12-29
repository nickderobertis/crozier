

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aggregate import Aggregate
from .measure_source import MeasureSource


class MeasureSpec(UniversalBaseModel):
    """
    One measured quantity and how its values are reduced within a group.
    """

    source: MeasureSource
    key: str
    aggregate: Aggregate

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
