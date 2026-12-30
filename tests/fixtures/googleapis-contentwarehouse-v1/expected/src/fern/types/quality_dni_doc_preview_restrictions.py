

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_dni_doc_preview_restrictions_favicon_display import QualityDniDocPreviewRestrictionsFaviconDisplay
from .quality_dni_doc_preview_restrictions_max_thumbnail_size import QualityDniDocPreviewRestrictionsMaxThumbnailSize
from .quality_dni_doc_preview_restrictions_max_thumbnail_size_from_publisher import (
    QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher,
)
from .quality_dni_extended_news_previews import QualityDniExtendedNewsPreviews


class QualityDniDocPreviewRestrictions(UniversalBaseModel):
    """
    Set of per-document markup restrictions based on go/eucd-indexing-design. Used for EUCD and global preview compliance. Next ID: 17
    """

    byline_date_secs: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bylineDateSecs"),
        pydantic.Field(
            alias="bylineDateSecs",
            description="Publish date set by webmaster. See detailed description here: http://shortn/_1eC0zzjR7k. Note that this will currently only be set for canonical documents where byline date could be extracted.",
        ),
    ] = None
    """
    Publish date set by webmaster. See detailed description here: http://shortn/_1eC0zzjR7k. Note that this will currently only be set for canonical documents where byline date could be extracted.
    """

    crawl_ts_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crawlTsUsec"),
        pydantic.Field(
            alias="crawlTsUsec",
            description="The time that the info in this attachment was computed during crawl, in microseconds.",
        ),
    ] = None
    """
    The time that the info in this attachment was computed during crawl, in microseconds.
    """

    extended_news_previews_domain: typing_extensions.Annotated[
        typing.Optional[QualityDniExtendedNewsPreviews],
        FieldMetadata(alias="extendedNewsPreviewsDomain"),
        pydantic.Field(
            alias="extendedNewsPreviewsDomain",
            description="Whether this document comes from a domain that is affected by Extended News Previews (ENP) and its status (approved/rejected).",
        ),
    ] = None
    """
    Whether this document comes from a domain that is affected by Extended News Previews (ENP) and its status (approved/rejected).
    """

    favicon_display: typing_extensions.Annotated[
        typing.Optional[QualityDniDocPreviewRestrictionsFaviconDisplay],
        FieldMetadata(alias="faviconDisplay"),
        pydantic.Field(
            alias="faviconDisplay",
            description="Whether the favicon for a given domain should be displayed. FAVICON_DISPLAY_UNSPECIFIED - Display the favicon DISABLE_FAVICON - the favicon should not be rendered by the feature",
        ),
    ] = None
    """
    Whether the favicon for a given domain should be displayed. FAVICON_DISPLAY_UNSPECIFIED - Display the favicon DISABLE_FAVICON - the favicon should not be rendered by the feature
    """

    firstseen_date_secs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstseenDateSecs"),
        pydantic.Field(
            alias="firstseenDateSecs",
            description="Firstseen date populated by indexing. It works as fallback to byline_date if it doesn't exist. Note that this will currently only be set for canonical documents where firstseen date could be populated.",
        ),
    ] = None
    """
    Firstseen date populated by indexing. It works as fallback to byline_date if it doesn't exist. Note that this will currently only be set for canonical documents where firstseen date could be populated.
    """

    is_amp: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAmp"),
        pydantic.Field(
            alias="isAmp",
            description="Only be true when the page itself is an AMP page. For paired AMP, the canonical page will have this bit as false.",
        ),
    ] = None
    """
    Only be true when the page itself is an AMP page. For paired AMP, the canonical page will have this bit as false.
    """

    is_eucd_domain: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isEucdDomain"), pydantic.Field(alias="isEucdDomain")
    ] = None
    max_snippet_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSnippetLength"),
        pydantic.Field(
            alias="maxSnippetLength",
            description="The max number of snippet characters allowed. Based on document markup. No limit if value is less than 0, Google could use any length of snippets. Default value 0 is the strictest restriction, to avoid violating mistakenly If not set, there is no snippet length policy to enforce. Features must first check has_max_snippet_length to avoid applying an overly strict policy.",
        ),
    ] = None
    """
    The max number of snippet characters allowed. Based on document markup. No limit if value is less than 0, Google could use any length of snippets. Default value 0 is the strictest restriction, to avoid violating mistakenly If not set, there is no snippet length policy to enforce. Features must first check has_max_snippet_length to avoid applying an overly strict policy.
    """

    max_snippet_length_from_publisher: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSnippetLengthFromPublisher"),
        pydantic.Field(
            alias="maxSnippetLengthFromPublisher",
            description="Same as the max_snippet_length, max_thumbnail_size, max_video_preview_secs listed above. But values are based on publisher's preferences from Search Console's robots meta tag tool.",
        ),
    ] = None
    """
    Same as the max_snippet_length, max_thumbnail_size, max_video_preview_secs listed above. But values are based on publisher's preferences from Search Console's robots meta tag tool.
    """

    max_snippet_length_publisher_default: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSnippetLengthPublisherDefault"),
        pydantic.Field(alias="maxSnippetLengthPublisherDefault"),
    ] = None
    max_thumbnail_size: typing_extensions.Annotated[
        typing.Optional[QualityDniDocPreviewRestrictionsMaxThumbnailSize],
        FieldMetadata(alias="maxThumbnailSize"),
        pydantic.Field(
            alias="maxThumbnailSize",
            description="The max thumbnail size allowed. Based on document markup Default value NONE is the strictest restriction, to avoid violating mistakenly. If not set, there is no thumbnail policy to enforce.",
        ),
    ] = None
    """
    The max thumbnail size allowed. Based on document markup Default value NONE is the strictest restriction, to avoid violating mistakenly. If not set, there is no thumbnail policy to enforce.
    """

    max_thumbnail_size_from_publisher: typing_extensions.Annotated[
        typing.Optional[QualityDniDocPreviewRestrictionsMaxThumbnailSizeFromPublisher],
        FieldMetadata(alias="maxThumbnailSizeFromPublisher"),
        pydantic.Field(alias="maxThumbnailSizeFromPublisher"),
    ] = None
    max_thumbnail_size_publisher_default: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxThumbnailSizePublisherDefault"),
        pydantic.Field(alias="maxThumbnailSizePublisherDefault"),
    ] = None
    max_video_preview_secs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxVideoPreviewSecs"),
        pydantic.Field(
            alias="maxVideoPreviewSecs",
            description="The max seconds of video preview allowed. Based on document markup. No limit if value is less than 0, Google could show any seconds of video. Default value 0 is the strictest restriction, to avoid violating mistakenly If not set, there is no preview length policy to enforce. Features must first check has_max_video_preview_secs to avoid applying an overly strict policy.",
        ),
    ] = None
    """
    The max seconds of video preview allowed. Based on document markup. No limit if value is less than 0, Google could show any seconds of video. Default value 0 is the strictest restriction, to avoid violating mistakenly If not set, there is no preview length policy to enforce. Features must first check has_max_video_preview_secs to avoid applying an overly strict policy.
    """

    max_video_preview_secs_from_publisher: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxVideoPreviewSecsFromPublisher"),
        pydantic.Field(alias="maxVideoPreviewSecsFromPublisher"),
    ] = None
    max_video_preview_secs_publisher_default: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxVideoPreviewSecsPublisherDefault"),
        pydantic.Field(alias="maxVideoPreviewSecsPublisherDefault"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
