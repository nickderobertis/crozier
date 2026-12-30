

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_repository_api_xtag import ImageRepositoryApiXtag


class ImageRepositoryApiXtagList(UniversalBaseModel):
    """
    XtagList -- a collection of Xtag instances with unique names. This would be associated with one specific piece of content.
    """

    xtags: typing.Optional[typing.List[ImageRepositoryApiXtag]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
