

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_safesearch_content_offensive_symbol_match import ImageSafesearchContentOffensiveSymbolMatch


class ImageSafesearchContentOffensiveSymbolDetection(UniversalBaseModel):
    matches: typing.Optional[typing.List[ImageSafesearchContentOffensiveSymbolMatch]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
