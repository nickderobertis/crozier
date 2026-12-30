

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .paginated_response_vec_link_response_data_item import PaginatedResponseVecLinkResponseDataItem
from .pagination_info import PaginationInfo


class PaginatedResponseVecLinkResponse(UniversalBaseModel):
    code: int
    data: typing.Optional[typing.List[PaginatedResponseVecLinkResponseDataItem]] = None
    message: str
    pagination: PaginationInfo

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
