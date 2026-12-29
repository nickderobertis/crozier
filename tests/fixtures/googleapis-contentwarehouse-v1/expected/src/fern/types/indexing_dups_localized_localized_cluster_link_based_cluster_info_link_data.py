

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_link_based_cluster_info_link_data_annotation_source import (
    IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource,
)


class IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkData(UniversalBaseModel):
    annotation_source: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(alias="annotationSource"),
    ] = None
    crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlTimestamp"),
        pydantic.Field(
            alias="crawlTimestamp",
            description="If set, represents the crawl timestamp. If not set, there is no known crawl timestamp for that url.",
        ),
    ] = None
    """
    If set, represents the crawl timestamp. If not set, there is no known crawl timestamp for that url.
    """

    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
