

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .book_source_summary import BookSourceSummary
from .page_meta import PageMeta


class BookSourceListResponse(UniversalBaseModel):
    items: typing.List[BookSourceSummary]
    meta: PageMeta

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
