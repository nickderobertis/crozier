

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_status import LinkStatus
from .phy_status import PhyStatus
from .port_config import PortConfig
from .port_counters import PortCounters


class SpComponentDetailsPortStatus(UniversalBaseModel):
    cfg: PortConfig
    counters: PortCounters
    link_status: LinkStatus
    phy_status: typing.Optional[PhyStatus] = None
    port: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
