

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .port_mappings_item_response_protocol import PortMappingsItemResponseProtocol


class PortMappingsItemResponse(UniversalBaseModel):
    internal: float
    external: float
    protocol: PortMappingsItemResponseProtocol

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
