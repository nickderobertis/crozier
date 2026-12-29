

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LegacyVideoInfoAudio(UniversalBaseModel):
    """
    Audio stream's metadata.
    """

    bitrate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Audio stream's bitrate.
    """

    codec: typing.Optional[str] = pydantic.Field(default=None)
    """
    Audio stream's codec.
    """

    sample_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Audio stream's sample rate.
    """

    channels: typing.Optional[str] = pydantic.Field(default=None)
    """
    Audio stream's number of channels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
