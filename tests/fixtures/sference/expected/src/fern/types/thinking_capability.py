

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thinking_capability_types import ThinkingCapabilityTypes


class ThinkingCapability(UniversalBaseModel):
    supported: typing.Optional[bool] = None
    types: typing.Optional[ThinkingCapabilityTypes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
