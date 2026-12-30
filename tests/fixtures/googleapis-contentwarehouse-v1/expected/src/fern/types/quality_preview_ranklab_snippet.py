

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_preview_chosen_snippet_info import QualityPreviewChosenSnippetInfo
from .quality_preview_snippet_brain_features import QualityPreviewSnippetBrainFeatures
from .quality_preview_snippet_document_features import QualityPreviewSnippetDocumentFeatures
from .quality_preview_snippet_experimental_features import QualityPreviewSnippetExperimentalFeatures
from .quality_preview_snippet_quality_features import QualityPreviewSnippetQualityFeatures
from .quality_preview_snippet_query_features import QualityPreviewSnippetQueryFeatures
from .quality_preview_snippet_query_term_coverage_features import QualityPreviewSnippetQueryTermCoverageFeatures
from .quality_preview_snippet_radish_features import QualityPreviewSnippetRadishFeatures


class QualityPreviewRanklabSnippet(UniversalBaseModel):
    """
    Snippet candidate related information and signal scores. This message is used for both snippet scoring and ranklab features recording. Next ID: 12 ================== Features populated in production =======================
    """

    brain_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetBrainFeatures],
        FieldMetadata(alias="brainFeatures"),
        pydantic.Field(alias="brainFeatures", description="Features from SnippetFlow in Superroot."),
    ] = None
    """
    Features from SnippetFlow in Superroot.
    """

    document_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetDocumentFeatures],
        FieldMetadata(alias="documentFeatures"),
        pydantic.Field(alias="documentFeatures"),
    ] = None
    experimental_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetExperimentalFeatures],
        FieldMetadata(alias="experimentalFeatures"),
        pydantic.Field(alias="experimentalFeatures", description="For experimental usage, not populated yet."),
    ] = None
    """
    For experimental usage, not populated yet.
    """

    final_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalScore"),
        pydantic.Field(alias="finalScore", description="The final score of this candidate."),
    ] = None
    """
    The final score of this candidate.
    """

    is_muppet_selected_snippet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMuppetSelectedSnippet"),
        pydantic.Field(alias="isMuppetSelectedSnippet", description="Is this the candidate chosen by Muppet scorer."),
    ] = None
    """
    Is this the candidate chosen by Muppet scorer.
    """

    original_query_term_coverage_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetQueryTermCoverageFeatures],
        FieldMetadata(alias="originalQueryTermCoverageFeatures"),
        pydantic.Field(
            alias="originalQueryTermCoverageFeatures", description="Query term (original terms only) coverage features."
        ),
    ] = None
    """
    Query term (original terms only) coverage features.
    """

    quality_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetQualityFeatures],
        FieldMetadata(alias="qualityFeatures"),
        pydantic.Field(alias="qualityFeatures"),
    ] = None
    query_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetQueryFeatures],
        FieldMetadata(alias="queryFeatures"),
        pydantic.Field(alias="queryFeatures", description="Core set of snippet features."),
    ] = None
    """
    Core set of snippet features.
    """

    query_term_coverage_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetQueryTermCoverageFeatures],
        FieldMetadata(alias="queryTermCoverageFeatures"),
        pydantic.Field(
            alias="queryTermCoverageFeatures", description="Query term (including synonyms) coverage features."
        ),
    ] = None
    """
    Query term (including synonyms) coverage features.
    """

    radish_features: typing_extensions.Annotated[
        typing.Optional[QualityPreviewSnippetRadishFeatures],
        FieldMetadata(alias="radishFeatures"),
        pydantic.Field(alias="radishFeatures", description="Radish related information."),
    ] = None
    """
    Radish related information.
    """

    snippet_info: typing_extensions.Annotated[
        typing.Optional[QualityPreviewChosenSnippetInfo],
        FieldMetadata(alias="snippetInfo"),
        pydantic.Field(alias="snippetInfo", description="Information to identify current chosen snippet."),
    ] = None
    """
    Information to identify current chosen snippet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
