

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_collections_id_search_response_data import PostCollectionsIdSearchResponseData


class PostCollectionsIdSearchResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[PostCollectionsIdSearchResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
