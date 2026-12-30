

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .biasing_per_doc_data import BiasingPerDocData
from .biasing_per_doc_data2 import BiasingPerDocData2
from .blog_per_doc_data import BlogPerDocData
from .book_citation_per_doc_data import BookCitationPerDocData
from .compressed_quality_signals import CompressedQualitySignals
from .content_attributions import ContentAttributions
from .country_country_attachment import CountryCountryAttachment
from .crowding_per_doc_data import CrowdingPerDocData
from .groups_per_doc_data import GroupsPerDocData
from .image_per_doc_data import ImagePerDocData
from .image_quality_sensitive_media_or_people_entities import ImageQualitySensitiveMediaOrPeopleEntities
from .indexing_docjoiner_serving_time_cluster_ids import IndexingDocjoinerServingTimeClusterIds
from .indexing_dups_localized_localized_cluster import IndexingDupsLocalizedLocalizedCluster
from .indexing_mobile_interstitials_proto_desktop_interstitials import (
    IndexingMobileInterstitialsProtoDesktopInterstitials,
)
from .indexing_mobile_volt_volt_per_doc_data import IndexingMobileVoltVoltPerDocData
from .kaltix_per_doc_data import KaltixPerDocData
from .logs_proto_indexing_crawler_id_crawler_id_proto import LogsProtoIndexingCrawlerIdCrawlerIdProto
from .mobile_per_doc_data import MobilePerDocData
from .ocean_per_doc_data import OceanPerDocData
from .official_pages_query_set import OfficialPagesQuerySet
from .per_doc_debug_event import PerDocDebugEvent
from .phil_per_doc_data import PhilPerDocData
from .premium_per_doc_data import PremiumPerDocData
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .quality_calypso_apps_link import QualityCalypsoAppsLink
from .quality_copia_firefly_site_signal import QualityCopiaFireflySiteSignal
from .quality_fringe_fringe_query_prior_per_doc_data import QualityFringeFringeQueryPriorPerDocData
from .quality_geo_brainloc_brainloc_attachment import QualityGeoBrainlocBrainlocAttachment
from .quality_nsr_nsr_data import QualityNsrNsrData
from .quality_orbit_asteroid_belt_document_intent_scores import QualityOrbitAsteroidBeltDocumentIntentScores
from .quality_product_product_site_data import QualityProductProductSiteData
from .quality_richsnippets_apps_protos_launch_app_info_per_doc_data import (
    QualityRichsnippetsAppsProtosLaunchAppInfoPerDocData,
)
from .quality_sherlock_knex_annotation import QualitySherlockKnexAnnotation
from .quality_travel_good_sites_data import QualityTravelGoodSitesData
from .quality_vidya_video_language_video_language import QualityVidyaVideoLanguageVideoLanguage
from .repository_annotations_rdfa_rdfa_rich_snippets_application import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplication,
)
from .repository_webref_webref_mustang_attachment import RepositoryWebrefWebrefMustangAttachment
from .s3audio_language_s3audio_language import S3AudioLanguageS3AudioLanguage
from .shingle_info_per_doc_data import ShingleInfoPerDocData
from .smartphone_per_doc_data import SmartphonePerDocData
from .social_personalization_knex_annotation import SocialPersonalizationKnexAnnotation
from .spam_brain_data import SpamBrainData
from .spam_cookbook_action import SpamCookbookAction
from .spam_muppetjoins_muppet_signals import SpamMuppetjoinsMuppetSignals
from .tool_bar_per_doc_data import ToolBarPerDocData
from .url_poisoning_data import UrlPoisoningData
from .video_per_doc_data import VideoPerDocData
from .watchpage_language_watch_page_language_result import WatchpageLanguageWatchPageLanguageResult
from .weboftrust_live_results_doc_attachments import WeboftrustLiveResultsDocAttachments


class PerDocData(UniversalBaseModel):
    """
    =========================================================================== # Make sure you read the comments in the bottom before you add any new field. NB: As noted in the comments, this protocol buffer is used in both indexing and serving. In mustang serving implementations we only decode perdocdata during the search phase, and so this protocol should only contain data used during search. See mustang/repos_www/attachments.proto:{MustangBasicInfo,MustangContentInfo} for protocols used during search and/or docinfo. Next available tag deprecated, use this (and look for commented out fields): blaze-bin/net/proto_compiler/protocol-compiler --freetags \\ indexer/perdocdata/perdocdata.proto Next tag: 223
    """

    blog_data: typing_extensions.Annotated[
        typing.Optional[BlogPerDocData], FieldMetadata(alias="BlogData"), pydantic.Field(alias="BlogData")
    ] = None
    book_citation_data: typing_extensions.Annotated[
        typing.Optional[BookCitationPerDocData],
        FieldMetadata(alias="BookCitationData"),
        pydantic.Field(
            alias="BookCitationData",
            description="the book citation data for each web page, the average size is about 10 bytes",
        ),
    ] = None
    """
    the book citation data for each web page, the average size is about 10 bytes
    """

    deprecated_author_obfuscated_gaia: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="DEPRECATEDAuthorObfuscatedGaia"),
        pydantic.Field(
            alias="DEPRECATEDAuthorObfuscatedGaia",
            description="The obfuscated google profile gaia id(s) of the author(s) of the document. This field is deprecated, use the string version.",
        ),
    ] = None
    """
    The obfuscated google profile gaia id(s) of the author(s) of the document. This field is deprecated, use the string version.
    """

    deprecated_quarantine_whitelist: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="DEPRECATEDQuarantineWhitelist"),
        pydantic.Field(alias="DEPRECATEDQuarantineWhitelist"),
    ] = None
    doc_level_spam_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DocLevelSpamScore"),
        pydantic.Field(
            alias="DocLevelSpamScore",
            description="The document spam score is represented as a 7-bits, going from 0 to 127.",
        ),
    ] = None
    """
    The document spam score is represented as a 7-bits, going from 0 to 127.
    """

    event: typing_extensions.Annotated[
        typing.Optional[typing.List[PerDocDebugEvent]],
        FieldMetadata(alias="Event"),
        pydantic.Field(
            alias="Event",
            description="Free form debug info. NB2: consider carefully what to save here. It's easy to eat lots of gfs space with debug info that nobody needs...",
        ),
    ] = None
    """
    Free form debug info. NB2: consider carefully what to save here. It's easy to eat lots of gfs space with debug info that nobody needs...
    """

    gibberish_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="GibberishScore"),
        pydantic.Field(
            alias="GibberishScore", description="The gibberish score is represented in 7 bits, going from 0 to 127."
        ),
    ] = None
    """
    The gibberish score is represented in 7 bits, going from 0 to 127.
    """

    groups_data: typing_extensions.Annotated[
        typing.Optional[GroupsPerDocData],
        FieldMetadata(alias="GroupsData"),
        pydantic.Field(alias="GroupsData", description="16 bytes of groups2 data: used only in groups2 index"),
    ] = None
    """
    16 bytes of groups2 data: used only in groups2 index
    """

    is_anchor_bayes_spam: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsAnchorBayesSpam"),
        pydantic.Field(
            alias="IsAnchorBayesSpam", description="Is this document considered spam by the anchor bayes classifier?"
        ),
    ] = None
    """
    Is this document considered spam by the anchor bayes classifier?
    """

    keyword_stuffing_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="KeywordStuffingScore"),
        pydantic.Field(
            alias="KeywordStuffingScore",
            description="The keyword stuffing score is represented in 7 bits, going from 0 to 127.",
        ),
    ] = None
    """
    The keyword stuffing score is represented in 7 bits, going from 0 to 127.
    """

    mobile_data: typing_extensions.Annotated[
        typing.Optional[MobilePerDocData],
        FieldMetadata(alias="MobileData"),
        pydantic.Field(
            alias="MobileData", description="Additional metadata for lowend mobile documents in the Google index."
        ),
    ] = None
    """
    Additional metadata for lowend mobile documents in the Google index.
    """

    original_content_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="OriginalContentScore"),
        pydantic.Field(
            alias="OriginalContentScore",
            description="The original content score is represented as a 7-bits, going from 0 to 127. Only pages with little content have this field. The actual original content score ranges from 0 to 512. It is encoded with quality_q2::OriginalContentUtil::EncodeOriginalContentScore(). To decode the value, use quality_q2::OriginalContentUtil::DecodeOriginalContentScore().",
        ),
    ] = None
    """
    The original content score is represented as a 7-bits, going from 0 to 127. Only pages with little content have this field. The actual original content score ranges from 0 to 512. It is encoded with quality_q2::OriginalContentUtil::EncodeOriginalContentScore(). To decode the value, use quality_q2::OriginalContentUtil::DecodeOriginalContentScore().
    """

    premium_data: typing_extensions.Annotated[
        typing.Optional[PremiumPerDocData],
        FieldMetadata(alias="PremiumData"),
        pydantic.Field(
            alias="PremiumData", description="Additional metadata for Premium document in the Google index."
        ),
    ] = None
    """
    Additional metadata for Premium document in the Google index.
    """

    quarantine_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="QuarantineInfo"),
        pydantic.Field(
            alias="QuarantineInfo",
            description="bitmask of QuarantineBits (or'd together) used to store quarantine related information. For example: QUARANTINE_WHITELIST | QUARANTINE_URLINURL.",
        ),
    ] = None
    """
    bitmask of QuarantineBits (or'd together) used to store quarantine related information. For example: QUARANTINE_WHITELIST | QUARANTINE_URLINURL.
    """

    scaled_expt_indy_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledExptIndyRank"),
        pydantic.Field(
            alias="ScaledExptIndyRank",
            description="DEPRECATED ---------------------------------------------------------------- Please do not use these fields in any new code. experimental",
        ),
    ] = None
    """
    DEPRECATED ---------------------------------------------------------------- Please do not use these fields in any new code. experimental
    """

    scaled_expt_indy_rank2: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledExptIndyRank2"),
        pydantic.Field(alias="ScaledExptIndyRank2", description="experimental"),
    ] = None
    """
    experimental
    """

    scaled_expt_indy_rank3: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledExptIndyRank3"),
        pydantic.Field(alias="ScaledExptIndyRank3", description="experimental"),
    ] = None
    """
    experimental
    """

    scaled_expt_spam_score_eric: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledExptSpamScoreEric"),
        pydantic.Field(alias="ScaledExptSpamScoreEric"),
    ] = None
    scaled_expt_spam_score_yoram: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledExptSpamScoreYoram"),
        pydantic.Field(alias="ScaledExptSpamScoreYoram"),
    ] = None
    scaled_indy_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledIndyRank"),
        pydantic.Field(
            alias="ScaledIndyRank",
            description="The independence rank is represented as a 16-bit integer, which is multiplied by (max_indy_rank / 65536) to produce actual independence rank values. max_indy_rank is typically 0.84.",
        ),
    ] = None
    """
    The independence rank is represented as a 16-bit integer, which is multiplied by (max_indy_rank / 65536) to produce actual independence rank values. max_indy_rank is typically 0.84.
    """

    scaled_link_age_spam_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledLinkAgeSpamScore"),
        pydantic.Field(
            alias="ScaledLinkAgeSpamScore",
            description="End DEPRECATED ------------------------------------------------------------ Link age score is represented as a 7-bit integer, going from 0 to 127.",
        ),
    ] = None
    """
    End DEPRECATED ------------------------------------------------------------ Link age score is represented as a 7-bit integer, going from 0 to 127.
    """

    scaled_spam_score_eric: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ScaledSpamScoreEric"), pydantic.Field(alias="ScaledSpamScoreEric")
    ] = None
    scaled_spam_score_yoram: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ScaledSpamScoreYoram"),
        pydantic.Field(
            alias="ScaledSpamScoreYoram",
            description="Spamscores are represented as a 7-bit integer, going from 0 to 127.",
        ),
    ] = None
    """
    Spamscores are represented as a 7-bit integer, going from 0 to 127.
    """

    spam_word_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="SpamWordScore"),
        pydantic.Field(
            alias="SpamWordScore", description="The spamword score is represented in 7-bits, going from 0 to 127."
        ),
    ] = None
    """
    The spamword score is represented in 7-bits, going from 0 to 127.
    """

    tag_page_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TagPageScore"),
        pydantic.Field(
            alias="TagPageScore",
            description="Tag-site-ness of a page, repesented in 7-bits range from 0 to 100. Smaller value means worse tag page.",
        ),
    ] = None
    """
    Tag-site-ness of a page, repesented in 7-bits range from 0 to 100. Smaller value means worse tag page.
    """

    tool_bar_data: typing_extensions.Annotated[
        typing.Optional[ToolBarPerDocData], FieldMetadata(alias="ToolBarData"), pydantic.Field(alias="ToolBarData")
    ] = None
    whirlpool_discount: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="WhirlpoolDiscount"), pydantic.Field(alias="WhirlpoolDiscount")
    ] = None
    apps_link: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsLink],
        FieldMetadata(alias="appsLink"),
        pydantic.Field(
            alias="appsLink",
            description="AppsLink contains Android application IDs in outlinks. It is used to improve results ranking within applications universal. See http://go/apps-universal for the project details.",
        ),
    ] = None
    """
    AppsLink contains Android application IDs in outlinks. It is used to improve results ranking within applications universal. See http://go/apps-universal for the project details.
    """

    asteroid_belt_intents: typing_extensions.Annotated[
        typing.Optional[QualityOrbitAsteroidBeltDocumentIntentScores],
        FieldMetadata(alias="asteroidBeltIntents"),
        pydantic.Field(
            alias="asteroidBeltIntents",
            description="For indexing Asteroid Belt intent scores. See go/asteroid-belt for details.",
        ),
    ] = None
    """
    For indexing Asteroid Belt intent scores. See go/asteroid-belt for details.
    """

    author_obfuscated_gaia_str: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="authorObfuscatedGaiaStr"),
        pydantic.Field(alias="authorObfuscatedGaiaStr"),
    ] = None
    biasingdata: typing.Optional[BiasingPerDocData] = None
    biasingdata2: typing.Optional[BiasingPerDocData2] = pydantic.Field(default=None)
    """
    A replacement for BiasingPerDocData that is more space efficient. Once this is live everywhere, biasingdata will be deprecated.
    """

    body_words_to_tokens_ratio_begin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bodyWordsToTokensRatioBegin"),
        pydantic.Field(
            alias="bodyWordsToTokensRatioBegin",
            description="The body words over tokens ratios for the beginning part and whole doc. NB: To save space, field body_words_to_tokens_ratio_total is not set if it has the same value as body_words_to_tokens_ratio_begin (e.g., short docs).",
        ),
    ] = None
    """
    The body words over tokens ratios for the beginning part and whole doc. NB: To save space, field body_words_to_tokens_ratio_total is not set if it has the same value as body_words_to_tokens_ratio_begin (e.g., short docs).
    """

    body_words_to_tokens_ratio_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bodyWordsToTokensRatioTotal"),
        pydantic.Field(alias="bodyWordsToTokensRatioTotal"),
    ] = None
    brainloc: typing.Optional[QualityGeoBrainlocBrainlocAttachment] = pydantic.Field(default=None)
    """
    Brainloc contains location information for the document. See ariane/273189 for details.
    """

    commercial_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commercialScore"),
        pydantic.Field(
            alias="commercialScore",
            description="A measure of commerciality of the document Score > 0 indicates document is commercial (i.e. sells something) Computed by repository/pageclassifiers/parsehandler-commercial.cc",
        ),
    ] = None
    """
    A measure of commerciality of the document Score > 0 indicates document is commercial (i.e. sells something) Computed by repository/pageclassifiers/parsehandler-commercial.cc
    """

    compressed_quality_signals: typing_extensions.Annotated[
        typing.Optional[CompressedQualitySignals],
        FieldMetadata(alias="compressedQualitySignals"),
        pydantic.Field(alias="compressedQualitySignals"),
    ] = None
    compressed_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="compressedUrl"),
        pydantic.Field(alias="compressedUrl", description="Compressed URL string used for SETI."),
    ] = None
    """
    Compressed URL string used for SETI.
    """

    content_attributions: typing_extensions.Annotated[
        typing.Optional[ContentAttributions],
        FieldMetadata(alias="contentAttributions"),
        pydantic.Field(alias="contentAttributions"),
    ] = None
    country_info: typing_extensions.Annotated[
        typing.Optional[CountryCountryAttachment],
        FieldMetadata(alias="countryInfo"),
        pydantic.Field(
            alias="countryInfo",
            description="This field stores the country information for the document in the form of CountryAttachment.",
        ),
    ] = None
    """
    This field stores the country information for the document in the form of CountryAttachment.
    """

    crawl_pagerank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlPagerank"),
        pydantic.Field(
            alias="crawlPagerank",
            description="This field is used internally by the docjoiner to forward the crawl pageranks from original canonicals to canonicals we actually chose; outside sources should not set it, and it should not be present in actual docjoins or the index.",
        ),
    ] = None
    """
    This field is used internally by the docjoiner to forward the crawl pageranks from original canonicals to canonicals we actually chose; outside sources should not set it, and it should not be present in actual docjoins or the index.
    """

    crawler_id_proto: typing_extensions.Annotated[
        typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProto],
        FieldMetadata(alias="crawlerIdProto"),
        pydantic.Field(
            alias="crawlerIdProto",
            description="For crawler-ID variations, the crawling context applied to the document. See go/url, and the description in google3/indexing/crawler_id",
        ),
    ] = None
    """
    For crawler-ID variations, the crawling context applied to the document. See go/url, and the description in google3/indexing/crawler_id
    """

    crowdingdata: typing.Optional[CrowdingPerDocData] = None
    dates_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="datesInfo"),
        pydantic.Field(
            alias="datesInfo",
            description="Stores dates-related info (e.g. page is old based on its date annotations). Used in FreshnessTwiddler. Use encode/decode functions from quality/timebased/utils/dates-info-helper-inl.h",
        ),
    ] = None
    """
    Stores dates-related info (e.g. page is old based on its date annotations). Used in FreshnessTwiddler. Use encode/decode functions from quality/timebased/utils/dates-info-helper-inl.h
    """

    desktop_interstitials: typing_extensions.Annotated[
        typing.Optional[IndexingMobileInterstitialsProtoDesktopInterstitials],
        FieldMetadata(alias="desktopInterstitials"),
        pydantic.Field(
            alias="desktopInterstitials", description="Contains desktop interstitials signal for VOLT ranking change."
        ),
    ] = None
    """
    Contains desktop interstitials signal for VOLT ranking change.
    """

    domain_age: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="domainAge"), pydantic.Field(alias="domainAge", description="16-bit")
    ] = None
    """
    16-bit
    """

    events_date: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="eventsDate"),
        pydantic.Field(
            alias="eventsDate",
            description="Date for Events. A web page might list multiple events with different dates. We only take one date (start date) per event.",
        ),
    ] = None
    """
    Date for Events. A web page might list multiple events with different dates. We only take one date (start date) per event.
    """

    extra_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="extraData"),
        pydantic.Field(
            alias="extraData",
            description="This field is available only in the docjoins: it is cleared before building per-doc data in both Mustang and Teragoogle. (MessageSet is inefficient in space for serving data) Use this for all new fields that aren't needed during serving. Currently this field contains: * UrlSignals for the document level spam classifier (when the doclevelspamscore is set). * PerDocLangidData and realtimespam::ClassifierResult for the document level fresh spam classifier (when the doc-level fresh spam score is generated). * MicroblogDocQualitySignals for document-level microblog spam classifier. This only exists in Firebird for now. * spam_buckets::BucketsData for a document-structure hash",
        ),
    ] = None
    """
    This field is available only in the docjoins: it is cleared before building per-doc data in both Mustang and Teragoogle. (MessageSet is inefficient in space for serving data) Use this for all new fields that aren't needed during serving. Currently this field contains: * UrlSignals for the document level spam classifier (when the doclevelspamscore is set). * PerDocLangidData and realtimespam::ClassifierResult for the document level fresh spam classifier (when the doc-level fresh spam score is generated). * MicroblogDocQualitySignals for document-level microblog spam classifier. This only exists in Firebird for now. * spam_buckets::BucketsData for a document-structure hash
    """

    firefly_site_signal: typing_extensions.Annotated[
        typing.Optional[QualityCopiaFireflySiteSignal],
        FieldMetadata(alias="fireflySiteSignal"),
        pydantic.Field(
            alias="fireflySiteSignal",
            description="Contains Site signal information for Firefly ranking change. See http://ariane/313938 for more details.",
        ),
    ] = None
    """
    Contains Site signal information for Firefly ranking change. See http://ariane/313938 for more details.
    """

    freshbox_article_scores: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="freshboxArticleScores"),
        pydantic.Field(
            alias="freshboxArticleScores",
            description="Stores scores of freshness-related classifiers: freshbox article score, live blog score and host-level article score. The encoding/decoding API is in quality/freshness/freshbox/goldmine/freshbox_annotation_encoder.h. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_RYXS2lX2IV.",
        ),
    ] = None
    """
    Stores scores of freshness-related classifiers: freshbox article score, live blog score and host-level article score. The encoding/decoding API is in quality/freshness/freshbox/goldmine/freshbox_annotation_encoder.h. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_RYXS2lX2IV.
    """

    freshness_encoded_signals: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="freshnessEncodedSignals"),
        pydantic.Field(
            alias="freshnessEncodedSignals",
            description="Stores freshness and aging related data, such as time-related quality metrics predicted from url-pattern level signals. Use the encoding decoding API in quality/freshness/docclassifier/aging/encoded-pattern-signals.h This field is deprecated.",
        ),
    ] = None
    """
    Stores freshness and aging related data, such as time-related quality metrics predicted from url-pattern level signals. Use the encoding decoding API in quality/freshness/docclassifier/aging/encoded-pattern-signals.h This field is deprecated.
    """

    fringe_query_prior: typing_extensions.Annotated[
        typing.Optional[QualityFringeFringeQueryPriorPerDocData],
        FieldMetadata(alias="fringeQueryPrior"),
        pydantic.Field(
            alias="fringeQueryPrior",
            description="Contains encoded FringeQueryPrior information. Unlikely to be meaningful for anyone other than fringe-ranking team. Contact fringe-ranking team if any questions, but do NOT use directly without consulting them.",
        ),
    ] = None
    """
    Contains encoded FringeQueryPrior information. Unlikely to be meaningful for anyone other than fringe-ranking team. Contact fringe-ranking team if any questions, but do NOT use directly without consulting them.
    """

    geodata: typing.Optional[str] = pydantic.Field(default=None)
    """
    geo data; approx 24 bytes for 23M U.S. pages
    """

    home_page_info: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="homePageInfo"), pydantic.Field(alias="homePageInfo")
    ] = None
    homepage_pagerank_ns: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="homepagePagerankNs"),
        pydantic.Field(
            alias="homepagePagerankNs",
            description="The page-rank of the homepage of the site. Copied from the cdoc.doc().pagerank_ns() of the homepage.",
        ),
    ] = None
    """
    The page-rank of the homepage of the site. Copied from the cdoc.doc().pagerank_ns() of the homepage.
    """

    host_age: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="hostAge"),
        pydantic.Field(
            alias="hostAge",
            description="The earliest firstseen date of all pages in this host/domain. These data are used in twiddler to sandbox fresh spam in serving time. It is 16 bit and the time is day number after 2005-12-31, and all the previous time are set to 0. If this url's host_age == domain_age, then omit domain_age Please use //spam/content/siteage-util.h to convert the day between epoch second. Regarding usage of Sentinel values: We would like to check if a value exists in scoring bundle while using in Ranklab AST. For this having a sentinel value will help us know if the field exists or has a sentinel value (in the case it does not exist). 16-bit",
        ),
    ] = None
    """
    The earliest firstseen date of all pages in this host/domain. These data are used in twiddler to sandbox fresh spam in serving time. It is 16 bit and the time is day number after 2005-12-31, and all the previous time are set to 0. If this url's host_age == domain_age, then omit domain_age Please use //spam/content/siteage-util.h to convert the day between epoch second. Regarding usage of Sentinel values: We would like to check if a value exists in scoring bundle while using in Ranklab AST. For this having a sentinel value will help us know if the field exists or has a sentinel value (in the case it does not exist). 16-bit
    """

    host_nsr: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="hostNsr"),
        pydantic.Field(
            alias="hostNsr",
            description="Site rank computed for host-level sitechunks. This value encodes nsr, site_pr and new_nsr. See quality_nsr::util::ConvertNsrDataToHostNsr and go/nsr.",
        ),
    ] = None
    """
    Site rank computed for host-level sitechunks. This value encodes nsr, site_pr and new_nsr. See quality_nsr::util::ConvertNsrDataToHostNsr and go/nsr.
    """

    imagedata: typing.Optional[ImagePerDocData] = None
    in_newsstand: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inNewsstand"),
        pydantic.Field(
            alias="inNewsstand", description="This field indicates whether the document is in the newsstand corpus."
        ),
    ] = None
    """
    This field indicates whether the document is in the newsstand corpus.
    """

    is_hotdoc: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHotdoc"),
        pydantic.Field(
            alias="isHotdoc",
            description="Set by the FreshDocs instant doc joiner. See //indexing/instant/hotdocs/README and http://go/freshdocs-hotdocs.",
        ),
    ] = None
    """
    Set by the FreshDocs instant doc joiner. See //indexing/instant/hotdocs/README and http://go/freshdocs-hotdocs.
    """

    kaltixdata: typing.Optional[KaltixPerDocData] = None
    knex_annotation: typing_extensions.Annotated[
        typing.Optional[SocialPersonalizationKnexAnnotation],
        FieldMetadata(alias="knexAnnotation"),
        pydantic.Field(alias="knexAnnotation", description="For indexing k'nex annotations for FreshDocs."),
    ] = None
    """
    For indexing k'nex annotations for FreshDocs.
    """

    languages: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Plausible languages in order of decreasing plausibility. Language values are small, IE < 127 so this should compress to one byte each.
    """

    last_significant_update: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastSignificantUpdate"),
        pydantic.Field(
            alias="lastSignificantUpdate",
            description="Last significant update of the document. This is sourced from the quality_timebased.LastSignificantUpdate proto as computed by the LSUSelector from various signals. The value is a UNIX timestamp in seconds.",
        ),
    ] = None
    """
    Last significant update of the document. This is sourced from the quality_timebased.LastSignificantUpdate proto as computed by the LSUSelector from various signals. The value is a UNIX timestamp in seconds.
    """

    last_significant_update_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastSignificantUpdateInfo"),
        pydantic.Field(
            alias="lastSignificantUpdateInfo",
            description="Metadata about last significant update. Currently this only encodes the quality_timebased.LastSignificantUpdate.source field which contains the info on the source of the signal. NOTE: Please do not read the value directly. Use helpers from quality/timebased/lastsignificantupdate/lsu-helper.h instead.",
        ),
    ] = None
    """
    Metadata about last significant update. Currently this only encodes the quality_timebased.LastSignificantUpdate.source field which contains the info on the source of the signal. NOTE: Please do not read the value directly. Use helpers from quality/timebased/lastsignificantupdate/lsu-helper.h instead.
    """

    launch_app_info: typing_extensions.Annotated[
        typing.Optional[QualityRichsnippetsAppsProtosLaunchAppInfoPerDocData],
        FieldMetadata(alias="launchAppInfo"),
        pydantic.Field(
            alias="launchAppInfo",
            description="Info on how to launch a mobile app to consume this document's content, if applicable (see go/calypso).",
        ),
    ] = None
    """
    Info on how to launch a mobile app to consume this document's content, if applicable (see go/calypso).
    """

    live_results_data: typing_extensions.Annotated[
        typing.Optional[WeboftrustLiveResultsDocAttachments],
        FieldMetadata(alias="liveResultsData"),
        pydantic.Field(alias="liveResultsData"),
    ] = None
    localized_cluster: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedCluster],
        FieldMetadata(alias="localizedCluster"),
        pydantic.Field(
            alias="localizedCluster",
            description="Information on localized clusters, which is the relationship of translated and/or localized pages.",
        ),
    ] = None
    """
    Information on localized clusters, which is the relationship of translated and/or localized pages.
    """

    media_or_people_entities: typing_extensions.Annotated[
        typing.Optional[ImageQualitySensitiveMediaOrPeopleEntities],
        FieldMetadata(alias="mediaOrPeopleEntities"),
        pydantic.Field(
            alias="mediaOrPeopleEntities",
            description="Contains the mids of the 5 most topical entities annotated with selected KG collections. This information is currently used on Image Search to detect cases where results converged to mostly a single person or media entity. More details: go/result-set-convergence.",
        ),
    ] = None
    """
    Contains the mids of the 5 most topical entities annotated with selected KG collections. This information is currently used on Image Search to detect cases where results converged to mostly a single person or media entity. More details: go/result-set-convergence.
    """

    noimageframeoverlayreason: typing.Optional[int] = pydantic.Field(default=None)
    """
    If not 0, we should not show the image in overlay mode in image snippets
    """

    nsr_data_proto: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrData],
        FieldMetadata(alias="nsrDataProto"),
        pydantic.Field(
            alias="nsrDataProto",
            description="Stripped site-level signals, not present in the explicit nsr_* fields, nor compressed_quality_signals.",
        ),
    ] = None
    """
    Stripped site-level signals, not present in the explicit nsr_* fields, nor compressed_quality_signals.
    """

    nsr_is_covid_local_authority: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nsrIsCovidLocalAuthority"),
        pydantic.Field(
            alias="nsrIsCovidLocalAuthority",
            description="This field is propagated to shards. In addition, it is populated at serving time by go/web-signal-joins.",
        ),
    ] = None
    """
    This field is propagated to shards. In addition, it is populated at serving time by go/web-signal-joins.
    """

    nsr_is_election_authority: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nsrIsElectionAuthority"),
        pydantic.Field(
            alias="nsrIsElectionAuthority",
            description="This field is propagated to shards. It will also be populated at serving time by go/web-signal-joins (see b/168114815).",
        ),
    ] = None
    """
    This field is propagated to shards. It will also be populated at serving time by go/web-signal-joins (see b/168114815).
    """

    nsr_is_video_focused_site: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nsrIsVideoFocusedSite"),
        pydantic.Field(
            alias="nsrIsVideoFocusedSite",
            description="This field is propagated to shards. It will also be populated at serving time by go/web-signal-joins (see b/170607253). Bit indicating whether this site is video-focused, but not hosted on any major known video hosting domains.",
        ),
    ] = None
    """
    This field is propagated to shards. It will also be populated at serving time by go/web-signal-joins (see b/170607253). Bit indicating whether this site is video-focused, but not hosted on any major known video hosting domains.
    """

    nsr_sitechunk: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nsrSitechunk"),
        pydantic.Field(
            alias="nsrSitechunk",
            description="SiteChunk computed for nsr. It some cases it can use more information than just url (e.g. youtube channels). See NsrAnnotator for details. If sitechunk is longer than --populate_nsr_sitechunk_max_length (default=100), it will not get populated. This field might be compressed and needs to be decoded with quality_nsr::util::DecodeNsrSitechunk. See go/nsr-chunks for more details. This field contains only nontrivial primary chunks.",
        ),
    ] = None
    """
    SiteChunk computed for nsr. It some cases it can use more information than just url (e.g. youtube channels). See NsrAnnotator for details. If sitechunk is longer than --populate_nsr_sitechunk_max_length (default=100), it will not get populated. This field might be compressed and needs to be decoded with quality_nsr::util::DecodeNsrSitechunk. See go/nsr-chunks for more details. This field contains only nontrivial primary chunks.
    """

    num_urls: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numUrls"),
        pydantic.Field(
            alias="numUrls", description="Total number of urls encoded in the url section = # of alternate urls + 1"
        ),
    ] = None
    """
    Total number of urls encoded in the url section = # of alternate urls + 1
    """

    oceandata: typing.Optional[OceanPerDocData] = pydantic.Field(default=None)
    """
    28 bytes per page, only in the Ocean index
    """

    onsite_prominence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="onsiteProminence"),
        pydantic.Field(
            alias="onsiteProminence",
            description="Onsite prominence measures the importance of the document within its site. It is computed by propagating simulated traffic from the homepage and high craps click pages. It is a 13-bit int.",
        ),
    ] = None
    """
    Onsite prominence measures the importance of the document within its site. It is computed by propagating simulated traffic from the homepage and high craps click pages. It is a 13-bit int.
    """

    origin: typing.Optional[int] = None
    original_title_hard_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originalTitleHardTokenCount"),
        pydantic.Field(alias="originalTitleHardTokenCount", description="The number of hard tokens in the title."),
    ] = None
    """
    The number of hard tokens in the title.
    """

    page_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="pageTags"), pydantic.Field(alias="pageTags")
    ] = None
    pagerank: typing.Optional[float] = pydantic.Field(default=None)
    """
    Experimental pageranks (DEPRECATED; only pagerank in MustangBasicInfo is used).
    """

    pagerank0: typing.Optional[float] = None
    pagerank1: typing.Optional[float] = None
    pagerank2: typing.Optional[float] = None
    pageregions: typing.Optional[str] = pydantic.Field(default=None)
    """
    String that encodes the position ranges for different regions of the document. See "indexer/pageregion.h" for an explanation, and how to decode the string
    """

    phildata: typing.Optional[PhilPerDocData] = None
    product_sites_info: typing_extensions.Annotated[
        typing.Optional[QualityProductProductSiteData],
        FieldMetadata(alias="productSitesInfo"),
        pydantic.Field(alias="productSitesInfo", description="This field stores information about product sites."),
    ] = None
    """
    This field stores information about product sites.
    """

    queries_for_which_official: typing_extensions.Annotated[
        typing.Optional[OfficialPagesQuerySet],
        FieldMetadata(alias="queriesForWhichOfficial"),
        pydantic.Field(
            alias="queriesForWhichOfficial",
            description='The set of (query, country, language) triples for which this document is considered to be the official page. For example, www.britneyspears.com would be official for ("britney spears", "us", 0) and others (0 is English).',
        ),
    ] = None
    """
    The set of (query, country, language) triples for which this document is considered to be the official page. For example, www.britneyspears.com would be official for ("britney spears", "us", 0) and others (0 is English).
    """

    rosetta_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="rosettaLanguages"),
        pydantic.Field(
            alias="rosettaLanguages",
            description="Top two document language BCP-47 codes as generated by the RosettaLanguageAnnotator in the decreasing order of probability.",
        ),
    ] = None
    """
    Top two document language BCP-47 codes as generated by the RosettaLanguageAnnotator in the decreasing order of probability.
    """

    rs_application: typing_extensions.Annotated[
        typing.Optional[RepositoryAnnotationsRdfaRdfaRichSnippetsApplication],
        FieldMetadata(alias="rsApplication"),
        pydantic.Field(alias="rsApplication", description="Application information associated to the document."),
    ] = None
    """
    Application information associated to the document.
    """

    s3audio_language: typing_extensions.Annotated[
        typing.Optional[S3AudioLanguageS3AudioLanguage],
        FieldMetadata(alias="s3AudioLanguage"),
        pydantic.Field(
            alias="s3AudioLanguage",
            description="Primary video's audio language classified by S3 based Automatic Language Identification (only for watch pages).",
        ),
    ] = None
    """
    Primary video's audio language classified by S3 based Automatic Language Identification (only for watch pages).
    """

    saft_language_int: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="saftLanguageInt"),
        pydantic.Field(
            alias="saftLanguageInt",
            description="Top document language as generated by SAFT LangID. For now we store bare minimum: just the top 1 language value, converted to the language enum, and only when different from the first value in 'languages'.",
        ),
    ] = None
    """
    Top document language as generated by SAFT LangID. For now we store bare minimum: just the top 1 language value, converted to the language enum, and only when different from the first value in 'languages'.
    """

    scaled_selection_tier_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scaledSelectionTierRank"),
        pydantic.Field(
            alias="scaledSelectionTierRank",
            description="Selection tier rank is a language normalized score ranging from 0-32767 over the serving tier (Base, Zeppelins, Landfills) for this document. This is converted back to fractional position within the index tier by scaled_selection_tier_rank/32767.",
        ),
    ] = None
    """
    Selection tier rank is a language normalized score ranging from 0-32767 over the serving tier (Base, Zeppelins, Landfills) for this document. This is converted back to fractional position within the index tier by scaled_selection_tier_rank/32767.
    """

    science_doctype: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scienceDoctype"),
        pydantic.Field(
            alias="scienceDoctype",
            description="Scholar/Science Document type: <0 == not a Science Document -- default 0 == Science doc fully visible >0 == Science doc but limited visibility, the number is the visible terms",
        ),
    ] = None
    """
    Scholar/Science Document type: <0 == not a Science Document -- default 0 == Science doc fully visible >0 == Science doc but limited visibility, the number is the visible terms
    """

    science_holdings_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="scienceHoldingsIds"),
        pydantic.Field(alias="scienceHoldingsIds", description="Deprecated 2016/01/14."),
    ] = None
    """
    Deprecated 2016/01/14.
    """

    semantic_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="semanticDate"),
        pydantic.Field(
            alias="semanticDate",
            description="SemanticDate, estimated date of the content of a document based on the contents of the document (via parsing), anchors and related documents. Date is encoded as a 32-bits UNIX date (1970 Jan 1 epoch). Confidence is encoded using a SemanticDate specific format. For details of encoding, please refer to quality/freshness/docclassifier/semanticdate/public/semantic_date.proto",
        ),
    ] = None
    """
    SemanticDate, estimated date of the content of a document based on the contents of the document (via parsing), anchors and related documents. Date is encoded as a 32-bits UNIX date (1970 Jan 1 epoch). Confidence is encoded using a SemanticDate specific format. For details of encoding, please refer to quality/freshness/docclassifier/semanticdate/public/semantic_date.proto
    """

    semantic_date_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="semanticDateConfidence"),
        pydantic.Field(
            alias="semanticDateConfidence",
            description="DEPRECATED: semantic_date_confidence replaced by semantic_date_info.",
        ),
    ] = None
    """
    DEPRECATED: semantic_date_confidence replaced by semantic_date_info.
    """

    semantic_date_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="semanticDateInfo"),
        pydantic.Field(
            alias="semanticDateInfo",
            description="Info is encoded using a SemanticDate specific format. Contains confidence scores for day/month/year components as well as various meta data required by the freshness twiddlers.",
        ),
    ] = None
    """
    Info is encoded using a SemanticDate specific format. Contains confidence scores for day/month/year components as well as various meta data required by the freshness twiddlers.
    """

    serving_time_cluster_ids: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerServingTimeClusterIds],
        FieldMetadata(alias="servingTimeClusterIds"),
        pydantic.Field(
            alias="servingTimeClusterIds",
            description="A set of cluster ids which are generated in Alexandria and used to de-dup results at serving time.",
        ),
    ] = None
    """
    A set of cluster ids which are generated in Alexandria and used to de-dup results at serving time.
    """

    shingle_info: typing_extensions.Annotated[
        typing.Optional[ShingleInfoPerDocData], FieldMetadata(alias="shingleInfo"), pydantic.Field(alias="shingleInfo")
    ] = None
    smartphone_data: typing_extensions.Annotated[
        typing.Optional[SmartphonePerDocData],
        FieldMetadata(alias="smartphoneData"),
        pydantic.Field(
            alias="smartphoneData", description="Additional metadata for smartphone documents in the Google index."
        ),
    ] = None
    """
    Additional metadata for smartphone documents in the Google index.
    """

    smearing_max_total_offdomain_anchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="smearingMaxTotalOffdomainAnchors"),
        pydantic.Field(alias="smearingMaxTotalOffdomainAnchors"),
    ] = None
    socialgraph_node_name_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="socialgraphNodeNameFp"),
        pydantic.Field(
            alias="socialgraphNodeNameFp",
            description="For Social Search we store the fingerprint of the SG node name. This is used in one of the superroot's PRE_DOC twiddlers as a lookup key for the full Social Search data. PRE_DOC = twiddlers firing before the DocInfo request is sent to the mustang backend.",
        ),
    ] = None
    """
    For Social Search we store the fingerprint of the SG node name. This is used in one of the superroot's PRE_DOC twiddlers as a lookup key for the full Social Search data. PRE_DOC = twiddlers firing before the DocInfo request is sent to the mustang backend.
    """

    spam_cookbook_action: typing_extensions.Annotated[
        typing.Optional[SpamCookbookAction],
        FieldMetadata(alias="spamCookbookAction"),
        pydantic.Field(
            alias="spamCookbookAction", description="Actions based on Cookbook recipes that match the page."
        ),
    ] = None
    """
    Actions based on Cookbook recipes that match the page.
    """

    spam_muppet_signals: typing_extensions.Annotated[
        typing.Optional[SpamMuppetjoinsMuppetSignals],
        FieldMetadata(alias="spamMuppetSignals"),
        pydantic.Field(
            alias="spamMuppetSignals",
            description="Contains hacked site signals which will be used in query time joins. As of Oct'19, the field is stored in a separate corpus. It'll only be populated for in-flight requests between retrieve and full-score in perdocdata. So no extra storage is needed on muppet side.",
        ),
    ] = None
    """
    Contains hacked site signals which will be used in query time joins. As of Oct'19, the field is stored in a separate corpus. It'll only be populated for in-flight requests between retrieve and full-score in perdocdata. So no extra storage is needed on muppet side.
    """

    spambrain_data: typing_extensions.Annotated[
        typing.Optional[SpamBrainData],
        FieldMetadata(alias="spambrainData"),
        pydantic.Field(alias="spambrainData", description="Site level scores coming from spambrain."),
    ] = None
    """
    Site level scores coming from spambrain.
    """

    spambrain_total_doc_spam_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spambrainTotalDocSpamScore"),
        pydantic.Field(
            alias="spambrainTotalDocSpamScore",
            description="The document total spam score identified by spambrain, going from 0 to 1.",
        ),
    ] = None
    """
    The document total spam score identified by spambrain, going from 0 to 1.
    """

    spamrank: typing.Optional[int] = pydantic.Field(default=None)
    """
    The spamrank measures the likelihood that this document links to known spammers. Its value is between 0 and 65535.
    """

    spamtokens_content_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spamtokensContentScore"),
        pydantic.Field(
            alias="spamtokensContentScore",
            description="For SpamTokens content scores. Used in SiteBoostTwiddler to determine whether a page is UGC Spam. See go/spamtokens-dd for details.",
        ),
    ] = None
    """
    For SpamTokens content scores. Used in SiteBoostTwiddler to determine whether a page is UGC Spam. See go/spamtokens-dd for details.
    """

    time_sensitivity: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timeSensitivity"),
        pydantic.Field(alias="timeSensitivity", description="Encoded Document Time Sensitivity signal."),
    ] = None
    """
    Encoded Document Time Sensitivity signal.
    """

    title_hard_token_count_without_stopwords: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="titleHardTokenCountWithoutStopwords"),
        pydantic.Field(
            alias="titleHardTokenCountWithoutStopwords",
            description="Number of hard tokens originally in title without counting the stopwords.",
        ),
    ] = None
    """
    Number of hard tokens originally in title without counting the stopwords.
    """

    toolbar_pagerank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="toolbarPagerank"),
        pydantic.Field(
            alias="toolbarPagerank",
            description="A copy of the value stored in /namespace/indexing/wwwglobal//fakepr/* for this document. A value of quality_bakery::FakeprUtils::kUnknownToolbarPagerank indicates that we don't have toolbar pagerank for this document. A value between 0 and 10 (inclusive) means that this is the toolbar pagerank of the page. Finally, if this value is not set it means that the toolbar pagerank is equivalent to: quality_bakery::FakeprUtils::EstimatePreDemotionFromPagerankNearestSeeds( basic_info.pagerank_ns()) called on the MustangBasicInfo attachment for the same document.",
        ),
    ] = None
    """
    A copy of the value stored in /namespace/indexing/wwwglobal//fakepr/* for this document. A value of quality_bakery::FakeprUtils::kUnknownToolbarPagerank indicates that we don't have toolbar pagerank for this document. A value between 0 and 10 (inclusive) means that this is the toolbar pagerank of the page. Finally, if this value is not set it means that the toolbar pagerank is equivalent to: quality_bakery::FakeprUtils::EstimatePreDemotionFromPagerankNearestSeeds( basic_info.pagerank_ns()) called on the MustangBasicInfo attachment for the same document.
    """

    top_petacat_tax_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topPetacatTaxId"),
        pydantic.Field(
            alias="topPetacatTaxId",
            description="Top petacat of the site. Used in SiteboostTwiddler to determine result/query matching.",
        ),
    ] = None
    """
    Top petacat of the site. Used in SiteboostTwiddler to determine result/query matching.
    """

    top_petacat_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="topPetacatWeight"), pydantic.Field(alias="topPetacatWeight")
    ] = None
    travel_good_sites_info: typing_extensions.Annotated[
        typing.Optional[QualityTravelGoodSitesData],
        FieldMetadata(alias="travelGoodSitesInfo"),
        pydantic.Field(
            alias="travelGoodSitesInfo", description="This field stores information about good travel sites."
        ),
    ] = None
    """
    This field stores information about good travel sites.
    """

    trendspam_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="trendspamScore"),
        pydantic.Field(alias="trendspamScore", description="For now, the count of matching trendspam queries."),
    ] = None
    """
    For now, the count of matching trendspam queries.
    """

    tundra_cluster_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tundraClusterId"),
        pydantic.Field(
            alias="tundraClusterId",
            description="This field is propagated to shards. Stores clustering information on a site level for the Tundra project.",
        ),
    ] = None
    """
    This field is propagated to shards. Stores clustering information on a site level for the Tundra project.
    """

    uac_spam_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uacSpamScore"),
        pydantic.Field(
            alias="uacSpamScore",
            description="The uac spam score is represented in 7 bits, going from 0 to 127. Threshold is 64. Score >= 64 is considered as uac spam.",
        ),
    ] = None
    """
    The uac spam score is represented in 7 bits, going from 0 to 127. Threshold is 64. Score >= 64 is considered as uac spam.
    """

    url_after_redirects_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="urlAfterRedirectsFp"),
        pydantic.Field(
            alias="urlAfterRedirectsFp",
            description="These two fingerprints are used for de-duping results in a twiddler. They should only be populated by freshdocs, and will only be present for documents that are chosen to be canonicals in a cluster whose previous canonical is also in the index. Additionally, url_after_redirects_fp is only present if it is different from a fingerprint of the URL.",
        ),
    ] = None
    """
    These two fingerprints are used for de-duping results in a twiddler. They should only be populated by freshdocs, and will only be present for documents that are chosen to be canonicals in a cluster whose previous canonical is also in the index. Additionally, url_after_redirects_fp is only present if it is different from a fingerprint of the URL.
    """

    url_poisoning_data: typing_extensions.Annotated[
        typing.Optional[UrlPoisoningData],
        FieldMetadata(alias="urlPoisoningData"),
        pydantic.Field(
            alias="urlPoisoningData", description="Contains url poisoning data for suppressing spam documents."
        ),
    ] = None
    """
    Contains url poisoning data for suppressing spam documents.
    """

    v2knex_annotation: typing_extensions.Annotated[
        typing.Optional[QualitySherlockKnexAnnotation],
        FieldMetadata(alias="v2KnexAnnotation"),
        pydantic.Field(
            alias="v2KnexAnnotation", description="For indexing v2 k'nex, see/go/knex-v2-doc-annotation for details."
        ),
    ] = None
    """
    For indexing v2 k'nex, see/go/knex-v2-doc-annotation for details.
    """

    video_corpus_docid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoCorpusDocid"), pydantic.Field(alias="videoCorpusDocid")
    ] = None
    video_language: typing_extensions.Annotated[
        typing.Optional[QualityVidyaVideoLanguageVideoLanguage],
        FieldMetadata(alias="videoLanguage"),
        pydantic.Field(
            alias="videoLanguage",
            description="Audio-based language classified by Automatic Language Identification (only for watch pages).",
        ),
    ] = None
    """
    Audio-based language classified by Automatic Language Identification (only for watch pages).
    """

    videodata: typing.Optional[VideoPerDocData] = None
    volt_data: typing_extensions.Annotated[
        typing.Optional[IndexingMobileVoltVoltPerDocData],
        FieldMetadata(alias="voltData"),
        pydantic.Field(
            alias="voltData",
            description="Contains page UX signals for VOLT ranking change. See http://ariane/4025970 for more details.",
        ),
    ] = None
    """
    Contains page UX signals for VOLT ranking change. See http://ariane/4025970 for more details.
    """

    watchpage_language_result: typing_extensions.Annotated[
        typing.Optional[WatchpageLanguageWatchPageLanguageResult],
        FieldMetadata(alias="watchpageLanguageResult"),
        pydantic.Field(
            alias="watchpageLanguageResult",
            description="Language classified by the WatchPageLanguage Model (go/watchpage-language). Only present for watch pages.",
        ),
    ] = None
    """
    Language classified by the WatchPageLanguage Model (go/watchpage-language). Only present for watch pages.
    """

    webmirror_ecn_fp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webmirrorEcnFp"), pydantic.Field(alias="webmirrorEcnFp")
    ] = None
    webref_entities: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefMustangAttachment],
        FieldMetadata(alias="webrefEntities"),
        pydantic.Field(
            alias="webrefEntities", description="WebRef entities associated to the document. See go/webref for details."
        ),
    ] = None
    """
    WebRef entities associated to the document. See go/webref for details.
    """

    ymyl_health_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ymylHealthScore"),
        pydantic.Field(
            alias="ymylHealthScore",
            description="Stores scores of ymyl health classifier as defined at go/ymyl-classifier-dd. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_nfg9oAldou.",
        ),
    ] = None
    """
    Stores scores of ymyl health classifier as defined at go/ymyl-classifier-dd. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_nfg9oAldou.
    """

    ymyl_news_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ymylNewsScore"),
        pydantic.Field(
            alias="ymylNewsScore",
            description="Stores scores of ymyl news classifier as defined at go/ymyl-classifier-dd. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_nfg9oAldou.",
        ),
    ] = None
    """
    Stores scores of ymyl news classifier as defined at go/ymyl-classifier-dd. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_nfg9oAldou.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
