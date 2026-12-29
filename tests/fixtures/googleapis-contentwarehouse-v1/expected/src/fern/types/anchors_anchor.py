

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .anchors_anchor_source import AnchorsAnchorSource
from .proto2bridge_message_set import Proto2BridgeMessageSet


class AnchorsAnchor(UniversalBaseModel):
    bucket: typing.Optional[int] = None
    catfish_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="catfishTags"),
        pydantic.Field(
            alias="catfishTags",
            description="CATfish tags attached to a link. These are similar to link tags, except the values are created on the fly within Cookbook. See: http://sites/cookbook/exporting/indexing",
        ),
    ] = None
    """
    CATfish tags attached to a link. These are similar to link tags, except the values are created on the fly within Cookbook. See: http://sites/cookbook/exporting/indexing
    """

    compressed_image_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="compressedImageUrls"),
        pydantic.Field(
            alias="compressedImageUrls",
            description="If the anchor contained images, these image urls are stored here in compressed form.",
        ),
    ] = None
    """
    If the anchor contained images, these image urls are stored here in compressed form.
    """

    compressed_original_target_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="compressedOriginalTargetUrl"),
        pydantic.Field(
            alias="compressedOriginalTargetUrl",
            description="The anchor's original target url, compressed. Available only in Alexandria docjoins when the anchor is forwarded.",
        ),
    ] = None
    """
    The anchor's original target url, compressed. Available only in Alexandria docjoins when the anchor is forwarded.
    """

    context: typing.Optional[int] = None
    context2: typing.Optional[int] = pydantic.Field(default=None)
    """
    This is a hash of terms near the anchor. (This is a second-generation hash replacing the value stored in the 'context' field.)
    """

    creation_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="creationDate"),
        pydantic.Field(
            alias="creationDate",
            description="used for history - the first and last time we have seen this anchor. creation_date also used for Freshdocs Twitter indexing, a retweet is an anchor of the original tweet. This field records the time when a retweet is created.",
        ),
    ] = None
    """
    used for history - the first and last time we have seen this anchor. creation_date also used for Freshdocs Twitter indexing, a retweet is an anchor of the original tweet. This field records the time when a retweet is created.
    """

    deleted: typing.Optional[bool] = None
    deletion_date: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="deletionDate"), pydantic.Field(alias="deletionDate")
    ] = None
    demotionreason: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED
    """

    encoded_news_anchor_data: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedNewsAnchorData"),
        pydantic.Field(
            alias="encodedNewsAnchorData",
            description="Encoded data containing information about newsiness of anchor. Populated only if anchor is classified as coming from a newsy, high quality site. Encoded data for anchor sources are being stored in googledata/quality/freshness/news_anchors/encoded_news_anchors_data.txt Scores are being computed with quality/freshness/news_anchors/ routines.",
        ),
    ] = None
    """
    Encoded data containing information about newsiness of anchor. Populated only if anchor is classified as coming from a newsy, high quality site. Encoded data for anchor sources are being stored in googledata/quality/freshness/news_anchors/encoded_news_anchors_data.txt Scores are being computed with quality/freshness/news_anchors/ routines.
    """

    experimental: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, the anchor is for experimental purposes and should not be used in serving.
    """

    expired: typing.Optional[bool] = pydantic.Field(default=None)
    """
    true iff exp domain
    """

    firstseen_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstseenDate"),
        pydantic.Field(
            alias="firstseenDate",
            description="# days past Dec 31, 1994, 23:00:00 UTC (Unix time @788914800) that this link was first seen. Should never occupy more than 15 bits. NOTE: this is NOT the same as creation_date; firstseen_date is filled during link extraction",
        ),
    ] = None
    """
    # days past Dec 31, 1994, 23:00:00 UTC (Unix time @788914800) that this link was first seen. Should never occupy more than 15 bits. NOTE: this is NOT the same as creation_date; firstseen_date is filled during link extraction
    """

    firstseen_near_creation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="firstseenNearCreation"),
        pydantic.Field(
            alias="firstseenNearCreation",
            description="true if we think 'firstseen_date' is an accurate estimate of when the link was actually added to the source page. false if it may have existed for some time before we saw it.",
        ),
    ] = None
    """
    true if we think 'firstseen_date' is an accurate estimate of when the link was actually added to the source page. false if it may have existed for some time before we saw it.
    """

    fontsize: typing.Optional[int] = None
    forwarding_types: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="forwardingTypes"),
        pydantic.Field(
            alias="forwardingTypes",
            description="How the anchor is forwarded to the canonical, available only for forwarded anchors (i.e., the field is set). The forwarding types are defined in URLForwardingUtil (segindexer/segment-indexer-util.h). Always use URLForwardingUtil to access this field and use URLForwardingUtil::GetAnchorForwardingReason to get the explanation how the anchor is forwarded to the canonical. NOTE: Use with caution as it is only set for docjoins generated using the urlmap from repository/updater.",
        ),
    ] = None
    """
    How the anchor is forwarded to the canonical, available only for forwarded anchors (i.e., the field is set). The forwarding types are defined in URLForwardingUtil (segindexer/segment-indexer-util.h). Always use URLForwardingUtil to access this field and use URLForwardingUtil::GetAnchorForwardingReason to get the explanation how the anchor is forwarded to the canonical. NOTE: Use with caution as it is only set for docjoins generated using the urlmap from repository/updater.
    """

    fragment: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL fragment for this anchor (the foo in http://www.google.com#foo)
    """

    full_left_context: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fullLeftContext"),
        pydantic.Field(
            alias="fullLeftContext", description="The full context. These are not written out in the linklogs."
        ),
    ] = None
    """
    The full context. These are not written out in the linklogs.
    """

    full_right_context: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fullRightContext"),
        pydantic.Field(alias="fullRightContext"),
    ] = None
    is_local: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLocal"),
        pydantic.Field(
            alias="isLocal",
            description="The bit ~roughly~ indicates whether an anchor's source and target pages are on the same domain. Note: this plays no role in determining whether an anchor is onsite, ondomain, or offdomain in mustang (i.e., the bit above).",
        ),
    ] = None
    """
    The bit ~roughly~ indicates whether an anchor's source and target pages are on the same domain. Note: this plays no role in determining whether an anchor is onsite, ondomain, or offdomain in mustang (i.e., the bit above).
    """

    last_update_timestamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastUpdateTimestamp"),
        pydantic.Field(
            alias="lastUpdateTimestamp",
            description="Used for history and freshness tracking - the timestamp this anchor is updated in indexing.",
        ),
    ] = None
    """
    Used for history and freshness tracking - the timestamp this anchor is updated in indexing.
    """

    link_additional_info: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="linkAdditionalInfo"),
        pydantic.Field(
            alias="linkAdditionalInfo",
            description="Additional information related to the anchor, such as additional anchor text or scores.",
        ),
    ] = None
    """
    Additional information related to the anchor, such as additional anchor text or scores.
    """

    link_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="linkTags"),
        pydantic.Field(alias="linkTags", description="Contains info on link type, source page, etc."),
    ] = None
    """
    Contains info on link type, source page, etc.
    """

    locality: typing.Optional[int] = pydantic.Field(default=None)
    """
    For ranking purposes, the quality of an anchor is measured by its "locality" and "bucket". See quality/anchors/definitions.h for more information.
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    This is the offset for the first term in the anchor - it can be used as a unique ID for the anchor within the document and compared against all per-tag data. This is measured in bytes from the start of the document. We write this out to the linklogs to recover the original order of links after source/target forwarding. This is necessary for computing the global related data.
    """

    orig_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="origText"),
        pydantic.Field(
            alias="origText",
            description="Original text, including capitalization and punctuation. Runs of whitespace are collapsed into a single space.",
        ),
    ] = None
    """
    Original text, including capitalization and punctuation. Runs of whitespace are collapsed into a single space.
    """

    original_target_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalTargetDocid"),
        pydantic.Field(
            alias="originalTargetDocid",
            description="The docid of the anchor's original target. This field is available if and only if the anchor is forwarded.",
        ),
    ] = None
    """
    The docid of the anchor's original target. This field is available if and only if the anchor is forwarded.
    """

    pagerank_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pagerankWeight"),
        pydantic.Field(alias="pagerankWeight", description="Weight to be stored in linkmaps for pageranker"),
    ] = None
    """
    Weight to be stored in linkmaps for pageranker
    """

    parallel_links: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="parallelLinks"),
        pydantic.Field(
            alias="parallelLinks",
            description="The number of additional links from the same source page to the same target domain. Not populated if is_local is true.",
        ),
    ] = None
    """
    The number of additional links from the same source page to the same target domain. Not populated if is_local is true.
    """

    possibly_old_firstseen_date: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="possiblyOldFirstseenDate"),
        pydantic.Field(
            alias="possiblyOldFirstseenDate",
            description="DEPRECATED. It used to be set if firstseen_date is not set. It's to indicate that the anchor is possibly old, but we don't have enough information to tell until the linkage map is updated. TODO(hxu) rename it to possibly_old_firstseen_date_DEPRECATED after clean up other dependencies.",
        ),
    ] = None
    """
    DEPRECATED. It used to be set if firstseen_date is not set. It's to indicate that the anchor is possibly old, but we don't have enough information to tell until the linkage map is updated. TODO(hxu) rename it to possibly_old_firstseen_date_DEPRECATED after clean up other dependencies.
    """

    seti_pagerank_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="setiPagerankWeight"),
        pydantic.Field(alias="setiPagerankWeight", description="TEMPORARY"),
    ] = None
    """
    TEMPORARY
    """

    source: typing.Optional[AnchorsAnchorSource] = None
    source_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(
            alias="sourceType",
            description=" is to record the quality of the anchor's source page and is correlated with but not identical to the index tier of the source page. In the docjoins built by the indexing pipeline (Alexandria), - Anchors marked TYPE_HIGH_QUALITY are from base documents. - Anchors marked TYPE_MEDIUM_QUALITY are from documents of medium quality (roughly but not exactly supplemental tier documents). - Anchors marked TYPE_LOW_QUALITY are from documents of low quality (roughly but not exactly blackhole documents). Note that the source_type can also be used as an importance indicator of an anchor (a lower source_type value indicates a more important anchor), so it is important to enforce that TYPE_HIGH_QUALITY < TYPE_MEDIUM_QUALITY < TYPE_LOW_QUALITY To add a new source type in future, please maintain the proper relationship among the types as well. TYPE_FRESHDOCS, only available in freshdocs indexing, is a special case and is considered the same type as TYPE_HIGH_QUALITY for the purpose of anchor importance in duplicate anchor removal.",
        ),
    ] = None
    """
     is to record the quality of the anchor's source page and is correlated with but not identical to the index tier of the source page. In the docjoins built by the indexing pipeline (Alexandria), - Anchors marked TYPE_HIGH_QUALITY are from base documents. - Anchors marked TYPE_MEDIUM_QUALITY are from documents of medium quality (roughly but not exactly supplemental tier documents). - Anchors marked TYPE_LOW_QUALITY are from documents of low quality (roughly but not exactly blackhole documents). Note that the source_type can also be used as an importance indicator of an anchor (a lower source_type value indicates a more important anchor), so it is important to enforce that TYPE_HIGH_QUALITY < TYPE_MEDIUM_QUALITY < TYPE_LOW_QUALITY To add a new source type in future, please maintain the proper relationship among the types as well. TYPE_FRESHDOCS, only available in freshdocs indexing, is a special case and is considered the same type as TYPE_HIGH_QUALITY for the purpose of anchor importance in duplicate anchor removal.
    """

    target_url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="targetUrlEncoding"),
        pydantic.Field(
            alias="targetUrlEncoding",
            description="A given target URL may be found in different encodings in different documents. We store the URL encoding with each source anchor so that we can count them later to find the encoding most likely to be expected by the Web site. Around 0.7% of target URLs are expected to require a non-default value here. The default value 0 is referenced in C++ as webutil::kDefaultUrlEncoding. See also webutil/urlencoding.",
        ),
    ] = None
    """
    A given target URL may be found in different encodings in different documents. We store the URL encoding with each source anchor so that we can count them later to find the encoding most likely to be expected by the Web site. Around 0.7% of target URLs are expected to require a non-default value here. The default value 0 is referenced in C++ as webutil::kDefaultUrlEncoding. See also webutil/urlencoding.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Space-delimited anchor words. Text that needs segmentation (like CJK or Thai) is unsegmented, since we set FLAGS_segment_during_lexing to false in mr-linkextractor.cc .
    """

    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field is DEPRECATED and no longer filled. For source page crawl timestamp, use Source.crawl_timestamp. Next tag id should be 62.
    """

    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED: Now in link_tags
    """

    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    weights are 0-127
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
