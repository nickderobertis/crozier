

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capabilities import Capabilities
from .observatory_policy import ObservatoryPolicy


class OsdDataModel(UniversalBaseModel):
    observatory_policy: ObservatoryPolicy
    capabilities: Capabilities

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
