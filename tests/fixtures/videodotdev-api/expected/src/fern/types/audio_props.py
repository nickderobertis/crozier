

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AudioProps(UniversalBaseModel):
    duration_ms: typing.Optional[float] = pydantic.Field(default=None)
    """
    The duration of the audio in milliseconds
    """

    channels: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of channels in the audio
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
