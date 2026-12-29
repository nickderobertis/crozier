

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .ssid_all_of import SsidAllOf
from .ssid_properties import SsidProperties


class Ssid(SsidProperties, SsidAllOf):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
