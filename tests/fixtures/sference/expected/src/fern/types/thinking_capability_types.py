

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capability_flag import CapabilityFlag


class ThinkingCapabilityTypes(UniversalBaseModel):
    enabled: typing.Optional[CapabilityFlag] = None
    adaptive: typing.Optional[CapabilityFlag] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
