

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_preview_ranklab_title_data_source_type import QualityPreviewRanklabTitleDataSourceType
from .quality_preview_ranklab_title_doc_lang import QualityPreviewRanklabTitleDocLang
from .quality_preview_ranklab_title_per_type_quality import QualityPreviewRanklabTitlePerTypeQuality


class QualityPreviewRanklabTitle(UniversalBaseModel):
    """
    A collection of data corresponding to a single title candidate. This will be used as: - a collection of signals to score and select titles in production - an input for training title models NOTE: When adding a floating point value for Ranklab purposes, use float32 instead of float64, because some of the Ranklab library still does not fully support float64. Next ID: 68
    """

    base_goldmine_final_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="baseGoldmineFinalScore"),
        pydantic.Field(alias="baseGoldmineFinalScore", description="`goldmine_final_score` value in base."),
    ] = None
    """
    `goldmine_final_score` value in base.
    """

    base_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="baseRank"),
        pydantic.Field(alias="baseRank", description="The ranking index of this candidate (starting from 0) in base."),
    ] = None
    """
    The ranking index of this candidate (starting from 0) in base.
    """

    data_source_type: typing_extensions.Annotated[
        typing.Optional[QualityPreviewRanklabTitleDataSourceType],
        FieldMetadata(alias="dataSourceType"),
        pydantic.Field(alias="dataSourceType", description="Title source type."),
    ] = None
    """
    Title source type.
    """

    doc_lang: typing_extensions.Annotated[
        typing.Optional[QualityPreviewRanklabTitleDocLang],
        FieldMetadata(alias="docLang"),
        pydantic.Field(
            alias="docLang",
            description="Document language for this title. It is used for model inference and hence flattened into RanklabTitle instead of RanklabDoc.",
        ),
    ] = None
    """
    Document language for this title. It is used for model inference and hence flattened into RanklabTitle instead of RanklabDoc.
    """

    doc_relevance: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="docRelevance"), pydantic.Field(alias="docRelevance")
    ] = None
    dup_tokens: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dupTokens"),
        pydantic.Field(
            alias="dupTokens",
            description='Numbers of duplicated tokens. For example, duplicated tokens for a title "dog cat cat cat" is 2 (for 2 extra "cat").',
        ),
    ] = None
    """
    Numbers of duplicated tokens. For example, duplicated tokens for a title "dog cat cat cat" is 2 (for 2 extra "cat").
    """

    forced_experiment_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="forcedExperimentScore"),
        pydantic.Field(
            alias="forcedExperimentScore", description="A score assigned for candidates forced by experiments."
        ),
    ] = None
    """
    A score assigned for candidates forced by experiments.
    """

    goldmine_adjusted_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineAdjustedScore"),
        pydantic.Field(
            alias="goldmineAdjustedScore",
            description="The score for `text` computed in Goldmine (AlternativeTitlesAnnotator) with additional scoring adjustments applied. Currently includes Blockbert scoring.",
        ),
    ] = None
    """
    The score for `text` computed in Goldmine (AlternativeTitlesAnnotator) with additional scoring adjustments applied. Currently includes Blockbert scoring.
    """

    goldmine_anchor_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineAnchorFactor"),
        pydantic.Field(
            alias="goldmineAnchorFactor",
            description="=============================================================== Internal boost feature signals used to compute `goldmine_page_score`. They are exposed only for debugging purpose.",
        ),
    ] = None
    """
    =============================================================== Internal boost feature signals used to compute `goldmine_page_score`. They are exposed only for debugging purpose.
    """

    goldmine_anchor_support_only: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineAnchorSupportOnly"),
        pydantic.Field(alias="goldmineAnchorSupportOnly"),
    ] = None
    goldmine_blockbert_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineBlockbertFactor"),
        pydantic.Field(alias="goldmineBlockbertFactor"),
    ] = None
    goldmine_body_factor: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineBodyFactor"), pydantic.Field(alias="goldmineBodyFactor")
    ] = None
    goldmine_final_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineFinalScore"),
        pydantic.Field(alias="goldmineFinalScore", description="Deprecated: use `goldmine_page_score` instead."),
    ] = None
    """
    Deprecated: use `goldmine_page_score` instead.
    """

    goldmine_foreign: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineForeign"), pydantic.Field(alias="goldmineForeign")
    ] = None
    goldmine_geometry_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineGeometryFactor"),
        pydantic.Field(alias="goldmineGeometryFactor"),
    ] = None
    goldmine_has_boilerplate_in_title: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineHasBoilerplateInTitle"),
        pydantic.Field(alias="goldmineHasBoilerplateInTitle"),
    ] = None
    goldmine_has_title_ngram: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineHasTitleNgram"),
        pydantic.Field(alias="goldmineHasTitleNgram"),
    ] = None
    goldmine_header_is_h1: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineHeaderIsH1"), pydantic.Field(alias="goldmineHeaderIsH1")
    ] = None
    goldmine_heading_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineHeadingFactor"),
        pydantic.Field(alias="goldmineHeadingFactor"),
    ] = None
    goldmine_is_bad_title: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineIsBadTitle"), pydantic.Field(alias="goldmineIsBadTitle")
    ] = None
    goldmine_is_heading_tag: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineIsHeadingTag"),
        pydantic.Field(alias="goldmineIsHeadingTag"),
    ] = None
    goldmine_is_title_tag: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineIsTitleTag"), pydantic.Field(alias="goldmineIsTitleTag")
    ] = None
    goldmine_is_truncated: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineIsTruncated"), pydantic.Field(alias="goldmineIsTruncated")
    ] = None
    goldmine_local_title_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineLocalTitleFactor"),
        pydantic.Field(alias="goldmineLocalTitleFactor"),
    ] = None
    goldmine_location_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineLocationFactor"),
        pydantic.Field(alias="goldmineLocationFactor"),
    ] = None
    goldmine_navboost_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineNavboostFactor"),
        pydantic.Field(alias="goldmineNavboostFactor"),
    ] = None
    goldmine_og_title_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineOgTitleFactor"),
        pydantic.Field(alias="goldmineOgTitleFactor"),
    ] = None
    goldmine_on_page_demotion_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineOnPageDemotionFactor"),
        pydantic.Field(alias="goldmineOnPageDemotionFactor"),
    ] = None
    goldmine_other_boost_feature_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="goldmineOtherBoostFeatureCount"),
        pydantic.Field(
            alias="goldmineOtherBoostFeatureCount",
            description="The number of BoostFeatures present in AlternativeTitlesGeneator but not populated above.",
        ),
    ] = None
    """
    The number of BoostFeatures present in AlternativeTitlesGeneator but not populated above.
    """

    goldmine_page_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldminePageScore"),
        pydantic.Field(
            alias="goldminePageScore",
            description="The score for the `text` computed in Goldmine (AlternativeTitlesAnnotator). ",
        ),
    ] = None
    """
    The score for the `text` computed in Goldmine (AlternativeTitlesAnnotator). 
    """

    goldmine_readability_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineReadabilityScore"),
        pydantic.Field(alias="goldmineReadabilityScore"),
    ] = None
    goldmine_salient_term_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineSalientTermFactor"),
        pydantic.Field(alias="goldmineSalientTermFactor"),
    ] = None
    goldmine_sitename_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineSitenameFactor"),
        pydantic.Field(alias="goldmineSitenameFactor"),
    ] = None
    goldmine_sub_heading: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineSubHeading"), pydantic.Field(alias="goldmineSubHeading")
    ] = None
    goldmine_title_tag_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineTitleTagFactor"),
        pydantic.Field(alias="goldmineTitleTagFactor"),
    ] = None
    goldmine_trust_factor: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goldmineTrustFactor"), pydantic.Field(alias="goldmineTrustFactor")
    ] = None
    goldmine_url_match_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="goldmineUrlMatchFactor"),
        pydantic.Field(alias="goldmineUrlMatchFactor"),
    ] = None
    has_site_info: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasSiteInfo"),
        pydantic.Field(alias="hasSiteInfo", description="Whether a title contains site information."),
    ] = None
    """
    Whether a title contains site information.
    """

    is_truncated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTruncated"),
        pydantic.Field(alias="isTruncated", description="Whether this title candidate is truncated or not."),
    ] = None
    """
    Whether this title candidate is truncated or not.
    """

    is_valid: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isValid"),
        pydantic.Field(alias="isValid", description="Whether a title is valid (i.e., not empty)."),
    ] = None
    """
    Whether a title is valid (i.e., not empty).
    """

    per_type_quality: typing_extensions.Annotated[
        typing.Optional[QualityPreviewRanklabTitlePerTypeQuality],
        FieldMetadata(alias="perTypeQuality"),
        pydantic.Field(
            alias="perTypeQuality", description="How good or bad this title is as a `data_source_type` title type."
        ),
    ] = None
    """
    How good or bad this title is as a `data_source_type` title type.
    """

    per_type_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="perTypeRank"),
        pydantic.Field(
            alias="perTypeRank", description="Rank of this title among titles of the same `data_source_type`."
        ),
    ] = None
    """
    Rank of this title among titles of the same `data_source_type`.
    """

    percent_body_title_tokens_covered: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="percentBodyTitleTokensCovered"),
        pydantic.Field(
            alias="percentBodyTitleTokensCovered",
            description='Numbers of body title tokens covered by this title, in range of [0, 1]. Not set if body title is considered "bad".',
        ),
    ] = None
    """
    Numbers of body title tokens covered by this title, in range of [0, 1]. Not set if body title is considered "bad".
    """

    percent_tokens_covered_by_body_title: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="percentTokensCoveredByBodyTitle"),
        pydantic.Field(
            alias="percentTokensCoveredByBodyTitle",
            description='Numbers of tokens covered by body title, in range of [0, 1]. Not set if body title is considered "bad".',
        ),
    ] = None
    """
    Numbers of tokens covered by body title, in range of [0, 1]. Not set if body title is considered "bad".
    """

    query_match: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="queryMatch"),
        pydantic.Field(
            alias="queryMatch",
            description="The number of (different) terms with a query match. It may include the match with any SQuery node (e.g., synonyms).",
        ),
    ] = None
    """
    The number of (different) terms with a query match. It may include the match with any SQuery node (e.g., synonyms).
    """

    query_match_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryMatchFraction"),
        pydantic.Field(
            alias="queryMatchFraction",
            description="A number of matched query terms divided by the number of all terms in query. Synonyms or other terms that appear in squery but not in the raw query are excluded. Takes values in [0, 1].",
        ),
    ] = None
    """
    A number of matched query terms divided by the number of all terms in query. Synonyms or other terms that appear in squery but not in the raw query are excluded. Takes values in [0, 1].
    """

    query_relevance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryRelevance"),
        pydantic.Field(alias="queryRelevance", description="Deprecated experimental features."),
    ] = None
    """
    Deprecated experimental features.
    """

    source_generated_title: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceGeneratedTitle"), pydantic.Field(alias="sourceGeneratedTitle")
    ] = None
    source_geometry: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceGeometry"), pydantic.Field(alias="sourceGeometry")
    ] = None
    source_heading_tag: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceHeadingTag"), pydantic.Field(alias="sourceHeadingTag")
    ] = None
    source_local_title: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceLocalTitle"), pydantic.Field(alias="sourceLocalTitle")
    ] = None
    source_offdomain_anchor: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sourceOffdomainAnchor"),
        pydantic.Field(alias="sourceOffdomainAnchor"),
    ] = None
    source_ondomain_anchor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceOndomainAnchor"), pydantic.Field(alias="sourceOndomainAnchor")
    ] = None
    source_onsite_anchor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceOnsiteAnchor"), pydantic.Field(alias="sourceOnsiteAnchor")
    ] = None
    source_title_tag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sourceTitleTag"),
        pydantic.Field(
            alias="sourceTitleTag",
            description="=============================================================== Title candidate's original source information. They are populated only for non-production environment for debugging purposes.",
        ),
    ] = None
    """
    =============================================================== Title candidate's original source information. They are populated only for non-production environment for debugging purposes.
    """

    source_transliterated_title: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sourceTransliteratedTitle"),
        pydantic.Field(alias="sourceTransliteratedTitle"),
    ] = None
    test_goldmine_final_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="testGoldmineFinalScore"),
        pydantic.Field(alias="testGoldmineFinalScore", description="`goldmine_final_score` value in test."),
    ] = None
    """
    `goldmine_final_score` value in test.
    """

    test_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="testRank"),
        pydantic.Field(alias="testRank", description="The ranking index of this candidate (starting from 0) in test."),
    ] = None
    """
    The ranking index of this candidate (starting from 0) in test.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title text to display. Populated for debugging purpose only, and won't be used for model inferences. This represetns the exact display text in SERP, with modifications like truncations or site-title appending involved.
    """

    width_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="widthFraction"),
        pydantic.Field(
            alias="widthFraction",
            description="A rendered width of this title divided by the max allowed width for title. Takes values in [0, 1].",
        ),
    ] = None
    """
    A rendered width of this title divided by the max allowed width for title. Takes values in [0, 1].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
