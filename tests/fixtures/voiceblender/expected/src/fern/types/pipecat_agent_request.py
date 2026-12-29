

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PipecatAgentRequest(UniversalBaseModel):
    websocket_url: str = pydantic.Field()
    """
    WebSocket URL of the Pipecat bot (e.g. ws://my-bot:8765)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
