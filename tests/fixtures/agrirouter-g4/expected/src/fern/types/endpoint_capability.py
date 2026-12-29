

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_capability_direction import EndpointCapabilityDirection


class EndpointCapability(UniversalBaseModel):
    message_type: str = pydantic.Field()
    """
    The message type that the endpoint can send or receive.
    See available types here:
    https://docs.agrirouter.com/agrirouter-interface-documentation/latest/tmt/overview.html
    """

    direction: EndpointCapabilityDirection

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
