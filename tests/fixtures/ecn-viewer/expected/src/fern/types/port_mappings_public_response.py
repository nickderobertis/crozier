

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .port_mappings_public_response_protocol import PortMappingsPublicResponseProtocol


class PortMappingsPublicResponse(UniversalBaseModel):
    internal: float
    external: float
    protocol: PortMappingsPublicResponseProtocol

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
