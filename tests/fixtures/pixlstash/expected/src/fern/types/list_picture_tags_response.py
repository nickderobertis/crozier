

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_item_response import TagItemResponse


class ListPictureTagsResponse(UniversalBaseModel):
    """
    Result of listing a single picture's tags.
    """

    id: typing.Optional[int] = None
    tags: typing.Optional[typing.List[TagItemResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
