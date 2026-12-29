

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mustang_repos_www_snippets_organic_list_snippet_response import MustangReposWwwSnippetsOrganicListSnippetResponse
from .quality_snippets_truncation_snippet_bolded_range import QualitySnippetsTruncationSnippetBoldedRange
from .quality_snippets_truncation_snippet_bolded_range_position import (
    QualitySnippetsTruncationSnippetBoldedRangePosition,
)
from .snippet_extra_info_snippet_candidate_info_extended_snippet import (
    SnippetExtraInfoSnippetCandidateInfoExtendedSnippet,
)
from .snippet_extra_info_snippet_candidate_info_snippet_type import SnippetExtraInfoSnippetCandidateInfoSnippetType
from .snippet_extra_info_snippet_scoring_info import SnippetExtraInfoSnippetScoringInfo


class SnippetExtraInfoSnippetCandidateInfo(UniversalBaseModel):
    """
    Next ID: 15
    """

    bolded_ranges: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySnippetsTruncationSnippetBoldedRange]],
        FieldMetadata(alias="boldedRanges"),
        pydantic.Field(alias="boldedRanges", description="Bolded ranges in the printed snippet lines."),
    ] = None
    """
    Bolded ranges in the printed snippet lines.
    """

    extended_snippet: typing_extensions.Annotated[
        typing.Optional[SnippetExtraInfoSnippetCandidateInfoExtendedSnippet],
        FieldMetadata(alias="extendedSnippet"),
        pydantic.Field(alias="extendedSnippet"),
    ] = None
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Candidate identifier number, unique among all snippet candidates under each document in each request. What does this number mean: - Muppet candidates: This equals to the candidate's rank by Muppet snippets scorer. - Superroot candidates: No specific meaning, this number should be larger than that of Muppet candidates. This field is used to: - Verify whether snippet brain chooses a different snippet from Muppet (the one chosen by Muppet is always in id 0). - Print debugging information and sort candidates in debug output.
    """

    is_muppet_selected_snippet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMuppetSelectedSnippet"),
        pydantic.Field(alias="isMuppetSelectedSnippet", description="If this snippet is chosen by Muppet."),
    ] = None
    """
    If this snippet is chosen by Muppet.
    """

    is_snippet_brain_bolding_triggered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSnippetBrainBoldingTriggered"),
        pydantic.Field(
            alias="isSnippetBrainBoldingTriggered",
            description="If SnippetsBrain bolding model triggered and a bolding span is generated.",
        ),
    ] = None
    """
    If SnippetsBrain bolding model triggered and a bolding span is generated.
    """

    list_info: typing_extensions.Annotated[
        typing.Optional[MustangReposWwwSnippetsOrganicListSnippetResponse],
        FieldMetadata(alias="listInfo"),
        pydantic.Field(
            alias="listInfo",
            description="List information for this candidate, only populated for RADISH_LIST snippets.",
        ),
    ] = None
    """
    List information for this candidate, only populated for RADISH_LIST snippets.
    """

    scoring_info: typing_extensions.Annotated[
        typing.Optional[SnippetExtraInfoSnippetScoringInfo],
        FieldMetadata(alias="scoringInfo"),
        pydantic.Field(alias="scoringInfo"),
    ] = None
    sentence_starts: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySnippetsTruncationSnippetBoldedRangePosition]],
        FieldMetadata(alias="sentenceStarts"),
        pydantic.Field(alias="sentenceStarts", description="Sentence starting positions in the printed snippet lines."),
    ] = None
    """
    Sentence starting positions in the printed snippet lines.
    """

    snippet: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Muppet fills snippet lines in `snippet` field.
    """

    snippet_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetText"),
        pydantic.Field(
            alias="snippetText",
            description="`snippet_text` will be filled by snippet brain flow in SR for model scoring and debugging purpose.",
        ),
    ] = None
    """
    `snippet_text` will be filled by snippet brain flow in SR for model scoring and debugging purpose.
    """

    snippet_type: typing_extensions.Annotated[
        typing.Optional[SnippetExtraInfoSnippetCandidateInfoSnippetType],
        FieldMetadata(alias="snippetType"),
        pydantic.Field(alias="snippetType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
