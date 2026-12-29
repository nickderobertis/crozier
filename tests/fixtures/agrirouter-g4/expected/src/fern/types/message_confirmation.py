

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MessageConfirmation(UniversalBaseModel):
    message_id: str = pydantic.Field()
    """
    The agrirouter message ID of the confirmed message.
    """

    endpoint_id: str = pydantic.Field()
    """
    The agrirouter endpoint ID that received the message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
