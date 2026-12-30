

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_safesearch_content_offensive_symbol_match_type import ImageSafesearchContentOffensiveSymbolMatchType


class ImageSafesearchContentOffensiveSymbolMatch(UniversalBaseModel):
    """
    Each entry corresponds to an image containing an offensive symbol.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence score of the match. The higher, the more likely to match the symbol.
    """

    type: typing.Optional[ImageSafesearchContentOffensiveSymbolMatchType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
