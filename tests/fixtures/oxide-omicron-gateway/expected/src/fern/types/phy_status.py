

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_status import LinkStatus
from .phy_type import PhyType


class PhyStatus(UniversalBaseModel):
    mac_link_up: LinkStatus
    media_link_up: LinkStatus
    ty: PhyType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
