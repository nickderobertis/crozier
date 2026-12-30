

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .indexing_embedded_content_fetch_host_count_counter import IndexingEmbeddedContentFetchHostCountCounter


class IndexingEmbeddedContentFetchHostCount(UniversalBaseModel):
    """
    Log how many urls finally goes to trawler on a host in rendering.
    """

    counter: typing.Optional[typing.List[IndexingEmbeddedContentFetchHostCountCounter]] = None
    host: typing.Optional[str] = None
    num: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
