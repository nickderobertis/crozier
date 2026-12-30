

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .consumable_state_attribute_remaining_unit import ConsumableStateAttributeRemainingUnit


class ConsumableStateAttributeRemaining(UniversalBaseModel):
    value: typing.Optional[float] = None
    unit: typing.Optional[ConsumableStateAttributeRemainingUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
