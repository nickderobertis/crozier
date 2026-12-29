

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .port_dev import PortDev
from .port_mode import PortMode
from .port_serdes import PortSerdes


class PortConfig(UniversalBaseModel):
    dev_num: int
    dev_type: PortDev
    mode: PortMode
    serdes_num: int
    serdes_type: PortSerdes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
