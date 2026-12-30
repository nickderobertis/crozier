

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_target_link_link import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkLink,
)
from .indexing_dups_localized_localized_cluster_target_link_target_doc_data_content_language import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage,
)
from .indexing_dups_localized_localized_cluster_target_link_target_doc_data_crawl_status import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus,
)


class IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocData(UniversalBaseModel):
    """
    Information about the URLs being validated.
    """

    content_language: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage],
        FieldMetadata(alias="contentLanguage"),
        pydantic.Field(alias="contentLanguage", description="The detected on-page content language of the document."),
    ] = None
    """
    The detected on-page content language of the document.
    """

    crawl_status: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus],
        FieldMetadata(alias="crawlStatus"),
        pydantic.Field(alias="crawlStatus"),
    ] = None
    crawl_timestamp_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlTimestampSeconds"),
        pydantic.Field(
            alias="crawlTimestampSeconds",
            description="The timestamp of the last crawl attempt from crawl_timestamp column.",
        ),
    ] = None
    """
    The timestamp of the last crawl attempt from crawl_timestamp column.
    """

    is_canonical: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCanonical"),
        pydantic.Field(
            alias="isCanonical", description="Whether the URL being validated is canonical at the time of processing."
        ),
    ] = None
    """
    Whether the URL being validated is canonical at the time of processing.
    """

    outgoing_link_data: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterTargetLinkLink]],
        FieldMetadata(alias="outgoingLinkData"),
        pydantic.Field(
            alias="outgoingLinkData",
            description="Repeated field for data about the outgoing hreflang links that appear in the document that the currently processed URL refers to.",
        ),
    ] = None
    """
    Repeated field for data about the outgoing hreflang links that appear in the document that the currently processed URL refers to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
