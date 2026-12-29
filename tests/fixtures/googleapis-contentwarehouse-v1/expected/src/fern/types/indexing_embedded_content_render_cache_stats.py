

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_embedded_content_render_cache_stats_render_cache import (
    IndexingEmbeddedContentRenderCacheStatsRenderCache,
)


class IndexingEmbeddedContentRenderCacheStats(UniversalBaseModel):
    """
    Fields used to track cache use in the rendering microservice. Next tag available: 6
    """

    cache_expire_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cacheExpireTimestampUsec"),
        pydantic.Field(
            alias="cacheExpireTimestampUsec",
            description="When the rendered content would expire from the cache in microseconds.",
        ),
    ] = None
    """
    When the rendered content would expire from the cache in microseconds.
    """

    crawled_simhash_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawledSimhashDistance"),
        pydantic.Field(alias="crawledSimhashDistance"),
    ] = None
    last_rendered_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastRenderedTimestampUsec"),
        pydantic.Field(
            alias="lastRenderedTimestampUsec",
            description="The last time the document was rendered, in microseconds. Does not update in case of cache use.",
        ),
    ] = None
    """
    The last time the document was rendered, in microseconds. Does not update in case of cache use.
    """

    render_cache: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderCacheStatsRenderCache],
        FieldMetadata(alias="renderCache"),
        pydantic.Field(alias="renderCache"),
    ] = None
    rendered_simhash_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="renderedSimhashDistance"),
        pydantic.Field(alias="renderedSimhashDistance"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
