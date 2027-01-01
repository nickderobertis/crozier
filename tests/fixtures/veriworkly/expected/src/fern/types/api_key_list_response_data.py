

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .api_key_list_item import ApiKeyListItem
from .offset_pagination_meta import OffsetPaginationMeta


class ApiKeyListResponseData(OffsetPaginationMeta):
    items: typing.Optional[typing.List[ApiKeyListItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
