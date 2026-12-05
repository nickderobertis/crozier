

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChatCompletionRequestAssistantMessageAudio(UniversalBaseModel):
    """
    Data about a previous audio response from the model.
    [Learn more](/docs/guides/audio).
    """

    id: str = pydantic.Field()
    """
    Unique identifier for a previous audio response from the model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
