

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .low_configuration import LowConfiguration
from .mid_configuration import MidConfiguration


class Configuration(UniversalBaseModel):
    ska_mid: MidConfiguration
    ska_low: LowConfiguration

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
