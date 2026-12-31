

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .item_protocol import ItemProtocol
from .spot_set_type_protocol_type import SpotSetTypeProtocolType


class SpotSetTypeProtocol(UniversalBaseModel):
    item_protocol: typing.Optional[ItemProtocol] = None
    type: typing.Optional[SpotSetTypeProtocolType] = pydantic.Field(default=None)
    """
    Spot set type `protocol`; Matches Items with the same Protocol as specified by this set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
