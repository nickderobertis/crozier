

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .port_mappings_request_protocol import PortMappingsRequestProtocol


class PortMappingsRequest(UniversalBaseModel):
    internal: float
    external: float
    protocol: typing.Optional[PortMappingsRequestProtocol] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
