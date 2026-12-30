

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_item_response import TagItemResponse


class BulkPictureTagsResponse(UniversalBaseModel):
    """
    Tags for a single picture in a bulk-fetch response.
    """

    id: int
    tags: typing.Optional[typing.List[TagItemResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
