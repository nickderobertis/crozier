

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .audio import Audio


class SoundEffect(Audio):
    """
    Representation of a sound effect asset.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sound effect category.
    """

    subcategory: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sound effect subcategory.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
