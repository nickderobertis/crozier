

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerFetchReplyDataFetchStatsClientStateStats(UniversalBaseModel):
    """
    Records stats about state changes on the client side if there're any. For example, there's a state of cache lookup when using private-cache client library.
    """

    wait_content_cache_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitContentCacheUsec"), pydantic.Field(alias="WaitContentCacheUsec")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
