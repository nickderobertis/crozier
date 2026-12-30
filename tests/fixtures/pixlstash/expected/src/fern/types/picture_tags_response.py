

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_item_response import TagItemResponse


class PictureTagsResponse(UniversalBaseModel):
    """
    Result of mutating a picture's tags (add/remove/clear).
    """

    status: str
    tags: typing.Optional[typing.List[TagItemResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
