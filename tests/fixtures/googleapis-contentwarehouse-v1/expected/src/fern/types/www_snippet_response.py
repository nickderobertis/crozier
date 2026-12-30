

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .extra_snippet_info_response import ExtraSnippetInfoResponse
from .list_snippet_response import ListSnippetResponse
from .long_structured_snippet import LongStructuredSnippet
from .mustang_repos_www_snippets_snippets_ranklab_features import MustangReposWwwSnippetsSnippetsRanklabFeatures
from .mustang_snippets_rendered_token import MustangSnippetsRenderedToken
from .orion_doc_entities_proto import OrionDocEntitiesProto
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .quality_dni_doc_preview_restrictions import QualityDniDocPreviewRestrictions
from .repository_annotations_mustang_sentiment_snippet_annotations import (
    RepositoryAnnotationsMustangSentimentSnippetAnnotations,
)
from .science_index_signal import ScienceIndexSignal
from .snippet_extra_info import SnippetExtraInfo
from .title_size_params import TitleSizeParams
from .www_doc_info import WwwDocInfo
from .www_meta_tag import WwwMetaTag
from .www_snippet_response_bitmap_pb import WwwSnippetResponseBitmapPb


class WwwSnippetResponse(UniversalBaseModel):
    """
    Per-document response for a www DocInfo request. Next field position: 55
    """

    answer_doc_matches: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="answerDocMatches"),
        pydantic.Field(
            alias="answerDocMatches",
            description="A list of answers that had at least one hit in the document. Answers are identified by their index into the QRewriteQueryParams_AnswerSnippetInfo array (see //query/proto/query-params.proto).",
        ),
    ] = None
    """
    A list of answers that had at least one hit in the document. Answers are identified by their index into the QRewriteQueryParams_AnswerSnippetInfo array (see //query/proto/query-params.proto).
    """

    chosen_body_tidbits: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="chosenBodyTidbits"),
        pydantic.Field(
            alias="chosenBodyTidbits",
            description="Tidbits chosen from the document body. Consists of repeated [begin, end) half-open ranges in token offsets from the beginning of the document.",
        ),
    ] = None
    """
    Tidbits chosen from the document body. Consists of repeated [begin, end) half-open ranges in token offsets from the beginning of the document.
    """

    doc_info: typing_extensions.Annotated[
        typing.Optional[WwwDocInfo], FieldMetadata(alias="docInfo"), pydantic.Field(alias="docInfo")
    ] = None
    doc_preview_restrictions: typing_extensions.Annotated[
        typing.Optional[QualityDniDocPreviewRestrictions],
        FieldMetadata(alias="docPreviewRestrictions"),
        pydantic.Field(alias="docPreviewRestrictions", description="DocPreviewRestrictions for canonical url."),
    ] = None
    """
    DocPreviewRestrictions for canonical url.
    """

    doc_preview_restrictions_for_amp: typing_extensions.Annotated[
        typing.Optional[QualityDniDocPreviewRestrictions],
        FieldMetadata(alias="docPreviewRestrictionsForAmp"),
        pydantic.Field(alias="docPreviewRestrictionsForAmp", description="DocPreviewRestrictions for amp result."),
    ] = None
    """
    DocPreviewRestrictions for amp result.
    """

    events: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bitfield of snippet events and the various events. See SnippetEvents in ./snippets/defines.h for details on the contents.
    """

    extra_info: typing_extensions.Annotated[
        typing.Optional[ExtraSnippetInfoResponse],
        FieldMetadata(alias="extraInfo"),
        pydantic.Field(alias="extraInfo", description="If requested, the extra snippet info"),
    ] = None
    """
    If requested, the extra snippet info
    """

    findy_tidbits: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="findyTidbits"),
        pydantic.Field(
            alias="findyTidbits",
            description='A bitvector of the tidbits in the snippet that are appropriate for the Quick Scroll (Findy) Chrome extension. Typically these contain "extra body matches", i.e., important query items not in the title.',
        ),
    ] = None
    """
    A bitvector of the tidbits in the snippet that are appropriate for the Quick Scroll (Findy) Chrome extension. Typically these contain "extra body matches", i.e., important query items not in the title.
    """

    has_message_type: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="hasMessageType"),
        pydantic.Field(alias="hasMessageType", description="Additional available data (message type ids)"),
    ] = None
    """
    Additional available data (message type ids)
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Additional data. Currently, this is used for sitelinks, localinfo, manybox, discussion metadata, richsnippets, similarpages and breadcrumbs.
    """

    is_login_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLoginPage"),
        pydantic.Field(alias="isLoginPage", description="True if the document represents a login page."),
    ] = None
    """
    True if the document represents a login page.
    """

    is_valid_result: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isValidResult"),
        pydantic.Field(
            alias="isValidResult",
            description="Assume this is true unless we discover that the result doesn't match the the query, in which case this result is invalid despite having returned docinfo.",
        ),
    ] = None
    """
    Assume this is true unless we discover that the result doesn't match the the query, in which case this result is invalid despite having returned docinfo.
    """

    keyword: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Document keywords
    """

    list_snippet: typing_extensions.Annotated[
        typing.Optional[ListSnippetResponse],
        FieldMetadata(alias="listSnippet"),
        pydantic.Field(alias="listSnippet", description="List snippet data."),
    ] = None
    """
    List snippet data.
    """

    list_summary: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listSummary"),
        pydantic.Field(alias="listSummary", description="List summary phrase for list pages."),
    ] = None
    """
    List summary phrase for list pages.
    """

    long_structured_snippet: typing_extensions.Annotated[
        typing.Optional[LongStructuredSnippet],
        FieldMetadata(alias="longStructuredSnippet"),
        pydantic.Field(
            alias="longStructuredSnippet",
            description="Returned if want_long_structured_snippets. If present, caller should ignore the normal snippet.",
        ),
    ] = None
    """
    Returned if want_long_structured_snippets. If present, caller should ignore the normal snippet.
    """

    matches_bitmap_encoded: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchesBitmapEncoded"),
        pydantic.Field(
            alias="matchesBitmapEncoded",
            description="Bitmap representing matches to leaf query terms within document (body section and url). It gets populated if query_matches_info = true.",
        ),
    ] = None
    """
    Bitmap representing matches to leaf query terms within document (body section and url). It gets populated if query_matches_info = true.
    """

    matches_bitmap_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="matchesBitmapSize"), pydantic.Field(alias="matchesBitmapSize")
    ] = None
    meta_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[WwwMetaTag]],
        FieldMetadata(alias="metaTags"),
        pydantic.Field(alias="metaTags", description="Meta tags"),
    ] = None
    """
    Meta tags
    """

    num_tokens_skipped_by_in_doc_restrictions_in_printing: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numTokensSkippedByInDocRestrictionsInPrinting"),
        pydantic.Field(
            alias="numTokensSkippedByInDocRestrictionsInPrinting",
            description="Similar to num_tokens_skipped_by_in_doc_restrictions_in_scoring, but this number is for tokens skipped during printing, since printer owns its own token info manager which populates tokens.",
        ),
    ] = None
    """
    Similar to num_tokens_skipped_by_in_doc_restrictions_in_scoring, but this number is for tokens skipped during printing, since printer owns its own token info manager which populates tokens.
    """

    num_tokens_skipped_by_in_doc_restrictions_in_scoring: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numTokensSkippedByInDocRestrictionsInScoring"),
        pydantic.Field(
            alias="numTokensSkippedByInDocRestrictionsInScoring",
            description="Number of tokens that is skipped because of in doc restrictions during scoring. This is an estimate, as the list of tokens is cached in TokenInfoManager. We should only monitor the cases where this number is too big or non-zero.",
        ),
    ] = None
    """
    Number of tokens that is skipped because of in doc restrictions during scoring. This is an estimate, as the list of tokens is cached in TokenInfoManager. We should only monitor the cases where this number is too big or non-zero.
    """

    number_of_pages: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numberOfPages"), pydantic.Field(alias="numberOfPages")
    ] = None
    obsolete_localinfo: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obsoleteLocalinfo"),
        pydantic.Field(alias="obsoleteLocalinfo", description="LocalWWWInfo"),
    ] = None
    """
    LocalWWWInfo
    """

    obsolete_manybox: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obsoleteManybox"),
        pydantic.Field(alias="obsoleteManybox", description="ManyboxData"),
    ] = None
    """
    ManyboxData
    """

    obsolete_sitemap: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obsoleteSitemap"),
        pydantic.Field(
            alias="obsoleteSitemap",
            description="These fields were previously optional messages, but CL 2388905 moved them into the MessageSet. However, at this time, old Mustang binaries are still deployed in production and probably will be around for awhile. So, servers which need to talk to old binaries and need to use these fields need to check both the obsolete versions and the MessageSet version. Sitemap",
        ),
    ] = None
    """
    These fields were previously optional messages, but CL 2388905 moved them into the MessageSet. However, at this time, old Mustang binaries are still deployed in production and probably will be around for awhile. So, servers which need to talk to old binaries and need to use these fields need to check both the obsolete versions and the MessageSet version. Sitemap
    """

    odp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Was odp used in the snippets? DEPRECATED - this is no longer populated as of June 2017.
    """

    orion_entities: typing_extensions.Annotated[
        typing.Optional[OrionDocEntitiesProto],
        FieldMetadata(alias="orionEntities"),
        pydantic.Field(alias="orionEntities", description="DEPRECATED If requested, the orion entities"),
    ] = None
    """
    DEPRECATED If requested, the orion entities
    """

    science_info: typing_extensions.Annotated[
        typing.Optional[ScienceIndexSignal],
        FieldMetadata(alias="scienceInfo"),
        pydantic.Field(alias="scienceInfo", description="Abbreviated bibliographic data from Google Scholar."),
    ] = None
    """
    Abbreviated bibliographic data from Google Scholar.
    """

    section_heading_anchor_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sectionHeadingAnchorName"),
        pydantic.Field(alias="sectionHeadingAnchorName"),
    ] = None
    section_heading_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sectionHeadingText"),
        pydantic.Field(
            alias="sectionHeadingText",
            description="If requested, the snippet generator may take note of query items present in an entry in an on-page table-of-contents (i.e. a series of on-page links to named anchors.) If so, these two fields contain the formatted and highlighted entry and the name of the on-page anchor it links to, respectively. This may be used by GWS to show a direct link to that named anchor on the page.",
        ),
    ] = None
    """
    If requested, the snippet generator may take note of query items present in an entry in an on-page table-of-contents (i.e. a series of on-page links to named anchors.) If so, these two fields contain the formatted and highlighted entry and the name of the on-page anchor it links to, respectively. This may be used by GWS to show a direct link to that named anchor on the page.
    """

    seen_not_term: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="seenNotTerm"),
        pydantic.Field(alias="seenNotTerm", description="Did a negative query term match the meta description?"),
    ] = None
    """
    Did a negative query term match the meta description?
    """

    sentiment_snippets: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryAnnotationsMustangSentimentSnippetAnnotations]],
        FieldMetadata(alias="sentimentSnippets"),
        pydantic.Field(alias="sentimentSnippets", description="DEPRECATED Sentiment snippets"),
    ] = None
    """
    DEPRECATED Sentiment snippets
    """

    site_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteDisplayName"),
        pydantic.Field(
            alias="siteDisplayName",
            description='The domain-level display name of the website, such as "Google" for google.com. See go/site-display-name for more details. As of Aug 2023, this field is being deprecated in favor of `info.[AlternativeTitlesResponse].site_display_name_response` field, which also contains host-level site display names with additional information.',
        ),
    ] = None
    """
    The domain-level display name of the website, such as "Google" for google.com. See go/site-display-name for more details. As of Aug 2023, this field is being deprecated in favor of `info.[AlternativeTitlesResponse].site_display_name_response` field, which also contains host-level site display names with additional information.
    """

    snippet_byline_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetBylineDate"),
        pydantic.Field(
            alias="snippetBylineDate",
            description="Byline date for time sensitive snippets. Most of the time it originates from quality_timebased::SyntacticDate and it is floored to PT midnight.",
        ),
    ] = None
    """
    Byline date for time sensitive snippets. Most of the time it originates from quality_timebased::SyntacticDate and it is floored to PT midnight.
    """

    snippet_extra_info: typing_extensions.Annotated[
        typing.Optional[SnippetExtraInfo],
        FieldMetadata(alias="snippetExtraInfo"),
        pydantic.Field(alias="snippetExtraInfo"),
    ] = None
    snippet_highlight_matches_bitmap: typing_extensions.Annotated[
        typing.Optional[typing.List[WwwSnippetResponseBitmapPb]],
        FieldMetadata(alias="snippetHighlightMatchesBitmap"),
        pydantic.Field(
            alias="snippetHighlightMatchesBitmap",
            description='List of bitmaps representing matches to leaf query terms within each of the highlighted snippet text fragments. Consecutive bitmaps correspond to consecutive text fragments. It gets populated iff return_query_snippet_highlight_matches = true. Example: document body section: "This cafe has pet friendly patio." squery: (a (o dog :o pet :syn:general) friendly :o (o restaurant :o cafe :syn:general)) Let\'s assume the returned snippet text contains the whole document body section where two fragments get highlighted as follows: "This *cafe* has *pet friendly* patio." Then, the returned snippet_highlight_matches_bitmap[] list will have two bitmaps: bitmap[0] = <"cafe" -> leaf term with index 4> = {encoded: DenseEncode("00001"), size: 5} bitmap[1] = <"pet" and "friendly" -> leaf terms with indexes 1 and 2> = {encoded: DenseEncode("011"), size: 3}',
        ),
    ] = None
    """
    List of bitmaps representing matches to leaf query terms within each of the highlighted snippet text fragments. Consecutive bitmaps correspond to consecutive text fragments. It gets populated iff return_query_snippet_highlight_matches = true. Example: document body section: "This cafe has pet friendly patio." squery: (a (o dog :o pet :syn:general) friendly :o (o restaurant :o cafe :syn:general)) Let's assume the returned snippet text contains the whole document body section where two fragments get highlighted as follows: "This *cafe* has *pet friendly* patio." Then, the returned snippet_highlight_matches_bitmap[] list will have two bitmaps: bitmap[0] = <"cafe" -> leaf term with index 4> = {encoded: DenseEncode("00001"), size: 5} bitmap[1] = <"pet" and "friendly" -> leaf terms with indexes 1 and 2> = {encoded: DenseEncode("011"), size: 3}
    """

    snippet_page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="snippetPageNumber"),
        pydantic.Field(
            alias="snippetPageNumber",
            description="If requested the page number on which the snippet begins. (Only for documents such as PDFs where page numbers are well-defined.)",
        ),
    ] = None
    """
    If requested the page number on which the snippet begins. (Only for documents such as PDFs where page numbers are well-defined.)
    """

    snippet_prefix_char_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="snippetPrefixCharCount"),
        pydantic.Field(
            alias="snippetPrefixCharCount",
            description="Character counts of snippet prefix, if any. E.g. section heading, list summary, byline date.",
        ),
    ] = None
    """
    Character counts of snippet prefix, if any. E.g. section heading, list summary, byline date.
    """

    snippet_rendered_token: typing_extensions.Annotated[
        typing.Optional[typing.List[MustangSnippetsRenderedToken]],
        FieldMetadata(alias="snippetRenderedToken"),
        pydantic.Field(alias="snippetRenderedToken", description="How tokens are rendered in generating snippet."),
    ] = None
    """
    How tokens are rendered in generating snippet.
    """

    snippethash: typing.Optional[str] = pydantic.Field(default=None)
    """
    A hash for duplicate detection. Two results with the same content can return different snippets if, for example, one has an ODP entry and the other does not. Gws can use this value reliably to filter duplicates. It is a hash of body only tidbits.
    """

    snippets_ranklab_features: typing_extensions.Annotated[
        typing.Optional[MustangReposWwwSnippetsSnippetsRanklabFeatures],
        FieldMetadata(alias="snippetsRanklabFeatures"),
        pydantic.Field(
            alias="snippetsRanklabFeatures", description="Records features to analyze titles/snippets in ranklab."
        ),
    ] = None
    """
    Records features to analyze titles/snippets in ranklab.
    """

    squery_fingerprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="squeryFingerprint"),
        pydantic.Field(alias="squeryFingerprint", description="This field is never set."),
    ] = None
    """
    This field is never set.
    """

    title_length_adjusted_for_browser_width: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="titleLengthAdjustedForBrowserWidth"),
        pydantic.Field(
            alias="titleLengthAdjustedForBrowserWidth",
            description="True if the title length is already adjusted for the browser width. If it is true, GWS needs not truncate the title.",
        ),
    ] = None
    """
    True if the title length is already adjusted for the browser width. If it is true, GWS needs not truncate the title.
    """

    title_rendered_token: typing_extensions.Annotated[
        typing.Optional[typing.List[MustangSnippetsRenderedToken]],
        FieldMetadata(alias="titleRenderedToken"),
        pydantic.Field(
            alias="titleRenderedToken",
            description="How tokens are rendered in generating title. Note: In rendering a title, the page title part and the site/host/domain title part can be flipped after initial rendering. The flip, if happened, may not be reflected in this field. That is, this field may contain the tokens in the original, pre-flip, order.",
        ),
    ] = None
    """
    How tokens are rendered in generating title. Note: In rendering a title, the page title part and the site/host/domain title part can be flipped after initial rendering. The flip, if happened, may not be reflected in this field. That is, this field may contain the tokens in the original, pre-flip, order.
    """

    title_size_params: typing_extensions.Annotated[
        typing.Optional[TitleSizeParams],
        FieldMetadata(alias="titleSizeParams"),
        pydantic.Field(alias="titleSizeParams", description="Will only be set when `title_use_num_of_chars` is false."),
    ] = None
    """
    Will only be set when `title_use_num_of_chars` is false.
    """

    truncated_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="truncatedTitle"),
        pydantic.Field(
            alias="truncatedTitle",
            description="Only for desktop web search. Please refer to Title.keep_original_title_and_populate_truncated_one for more details.",
        ),
    ] = None
    """
    Only for desktop web search. Please refer to Title.keep_original_title_and_populate_truncated_one for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
