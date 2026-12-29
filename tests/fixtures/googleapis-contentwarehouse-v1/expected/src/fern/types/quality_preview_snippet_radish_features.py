

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetRadishFeatures(UniversalBaseModel):
    answer_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="answerScore"),
        pydantic.Field(alias="answerScore", description="Answer score of the passage for this `navboost_query`."),
    ] = None
    """
    Answer score of the passage for this `navboost_query`.
    """

    navboost_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="navboostQuery"),
        pydantic.Field(alias="navboostQuery", description="Navboost query for this radish signal."),
    ] = None
    """
    Navboost query for this radish signal.
    """

    passage_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="passageCoverage"),
        pydantic.Field(
            alias="passageCoverage",
            description="The ratio of overlapping tokens between the radish passage and snippet candidate.",
        ),
    ] = None
    """
    The ratio of overlapping tokens between the radish passage and snippet candidate.
    """

    passage_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="passageType"),
        pydantic.Field(
            alias="passageType", description="Integer value of indexing::annotations::wa_passages::Passage::Type."
        ),
    ] = None
    """
    Integer value of indexing::annotations::wa_passages::Passage::Type.
    """

    query_passage_idx: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="queryPassageIdx"),
        pydantic.Field(alias="queryPassageIdx", description="The index of this passage under `navboost_query`."),
    ] = None
    """
    The index of this passage under `navboost_query`.
    """

    similarity_method: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="similarityMethod"),
        pydantic.Field(
            alias="similarityMethod",
            description="How the similarity score is computed. Integer value of mustang_repos_www_snippets::RadishSignalScoringInfo::SimilarityMethod.",
        ),
    ] = None
    """
    How the similarity score is computed. Integer value of mustang_repos_www_snippets::RadishSignalScoringInfo::SimilarityMethod.
    """

    similarity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="similarityScore"),
        pydantic.Field(
            alias="similarityScore",
            description="Similarity score between this `navboost_query` and the incoming query.",
        ),
    ] = None
    """
    Similarity score between this `navboost_query` and the incoming query.
    """

    snippet_coverage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="snippetCoverage"), pydantic.Field(alias="snippetCoverage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
