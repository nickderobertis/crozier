

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EndpointSubscription(UniversalBaseModel):
    message_type: str = pydantic.Field()
    """
    The message type that the endpoint is subscribed to.
    See available types here:
    https://docs.agrirouter.com/agrirouter-interface-documentation/latest/tmt/overview.html
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
