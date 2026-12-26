

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .audio import Audio


class Music(Audio):
    """
    Representation of a music asset.
    """

    album: typing.Optional[str] = pydantic.Field(default=None)
    """
    The album the music belongs to.
    """

    genre: typing.Optional[str] = pydantic.Field(default=None)
    """
    The genre of the music.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
