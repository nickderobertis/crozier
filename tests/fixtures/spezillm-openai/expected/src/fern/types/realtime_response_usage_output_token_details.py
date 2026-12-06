

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeResponseUsageOutputTokenDetails(UniversalBaseModel):
    """
    Details about the output tokens used in the Response.
    """

    text_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of text tokens used in the Response.
    """

    audio_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of audio tokens used in the Response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
