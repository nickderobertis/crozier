

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PlaybackRequest(UniversalBaseModel):
    url: str = pydantic.Field()
    """
    URL of the audio file (mutually exclusive with tone)
    """

    tone: str = pydantic.Field()
    """
    Built-in telephone tone name. Format: {country}_{type} or bare {type} (defaults to US). Types: ringback, busy, dial, congestion. Countries: us, gb, de, fr, au, jp, it, in, br, pl, ru. Examples: us_ringback, gb_busy, dial.
    """

    mime_type: str = pydantic.Field()
    """
    MIME type (e.g. audio/wav). Required when using url.
    """

    repeat: int = pydantic.Field()
    """
    Number of times to repeat playback (url only)
    """

    volume: int = pydantic.Field()
    """
    Volume adjustment in dB (-8 to 8)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
