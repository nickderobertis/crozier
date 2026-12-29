

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ElevenLabsAgentRequest(UniversalBaseModel):
    agent_id: str = pydantic.Field()
    """
    ElevenLabs agent ID
    """

    first_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Override the agent's first message
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language code (e.g. "en", "es")
    """

    dynamic_variables: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Key-value pairs passed to the agent as dynamic variables
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    API key override (falls back to ELEVENLABS_API_KEY env var)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
