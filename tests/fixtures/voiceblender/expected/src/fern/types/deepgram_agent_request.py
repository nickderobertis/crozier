

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeepgramAgentRequest(UniversalBaseModel):
    settings: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Full Deepgram agent settings object (agent.listen, agent.think, agent.speak, etc.). When omitted, sensible defaults are used (nova-3 STT, gpt-4o-mini LLM, aura-2-asteria-en TTS).
    """

    greeting: typing.Optional[str] = pydantic.Field(default=None)
    """
    Agent greeting message
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language code (e.g. "en", "es")
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    API key override (falls back to DEEPGRAM_API_KEY env var)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
