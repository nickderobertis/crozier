

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .throttle_condition import ThrottleCondition
from .throttle_limit import ThrottleLimit


class ConditionalGroup(UniversalBaseModel):
    conditions: typing.List[ThrottleCondition]
    description: typing.Optional[str] = None
    limit: ThrottleLimit

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
