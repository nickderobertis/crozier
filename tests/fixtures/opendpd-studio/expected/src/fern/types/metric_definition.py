

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .better_direction import BetterDirection


class MetricDefinition(UniversalBaseModel):
    aggregation: str
    better: BetterDirection
    display_name: str
    formula: str
    name: str
    notes: typing.Optional[str] = None
    requires_reference: typing.Optional[bool] = None
    unit: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
