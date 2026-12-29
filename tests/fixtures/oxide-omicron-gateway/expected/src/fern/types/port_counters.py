

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .packet_count import PacketCount


class PortCounters(UniversalBaseModel):
    link_down_sticky: bool
    phy_link_down_sticky: bool
    rx: PacketCount
    tx: PacketCount

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
