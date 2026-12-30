

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_target_link_link_annotation_source_info_annotation_source import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource,
)


class IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfo(UniversalBaseModel):
    """
    Message describing where was the link discovered and with what language annotation.
    """

    anchor_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anchorText"),
        pydantic.Field(
            alias="anchorText",
            description="Optional field for storing the anchor text the language code was extracted from. Applies to outlinks only.",
        ),
    ] = None
    """
    Optional field for storing the anchor text the language code was extracted from. Applies to outlinks only.
    """

    annotation_source: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(
            alias="annotationSource", description="Information about where the language code was extracted from."
        ),
    ] = None
    """
    Information about where the language code was extracted from.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="Language code extracted from the URL (hreflang or outlink). One URL can represent multiple language codes, like e.g. de-at and de-ch",
        ),
    ] = None
    """
    Language code extracted from the URL (hreflang or outlink). One URL can represent multiple language codes, like e.g. de-at and de-ch
    """

    source_feed_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceFeedUrl"),
        pydantic.Field(
            alias="sourceFeedUrl",
            description="Optional field that stores the feed URL where a Sitemap annotation was discovered. Only populated if annotation_source is SITEMAP.",
        ),
    ] = None
    """
    Optional field that stores the feed URL where a Sitemap annotation was discovered. Only populated if annotation_source is SITEMAP.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
