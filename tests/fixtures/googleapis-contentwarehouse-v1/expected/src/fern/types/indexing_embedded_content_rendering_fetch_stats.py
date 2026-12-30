

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_embedded_content_fetch_host_count import IndexingEmbeddedContentFetchHostCount


class IndexingEmbeddedContentRenderingFetchStats(UniversalBaseModel):
    """
    Fetch stats during rendering.
    """

    fetch_host_count: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingEmbeddedContentFetchHostCount]],
        FieldMetadata(alias="fetchHostCount"),
        pydantic.Field(
            alias="fetchHostCount",
            description="A host->count mapping to log how many embedded_links in each host finally goes to trawler during rendering.",
        ),
    ] = None
    """
    A host->count mapping to log how many embedded_links in each host finally goes to trawler during rendering.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
