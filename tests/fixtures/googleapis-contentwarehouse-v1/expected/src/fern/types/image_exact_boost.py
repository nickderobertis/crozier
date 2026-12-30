

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_exact_boost_nav_query import ImageExactBoostNavQuery


class ImageExactBoost(UniversalBaseModel):
    navquery: typing.Optional[typing.List[ImageExactBoostNavQuery]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
