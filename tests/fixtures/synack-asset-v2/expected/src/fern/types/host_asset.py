

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .asset import Asset
from .host_properties import HostProperties


class HostAsset(Asset):
    host: typing.Optional[HostProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
