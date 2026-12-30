

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snippet_extra_info_snippet_candidate_info import SnippetExtraInfoSnippetCandidateInfo
from .snippet_extra_info_snippets_brain_model_info import SnippetExtraInfoSnippetsBrainModelInfo


class SnippetExtraInfo(UniversalBaseModel):
    candidate_info: typing_extensions.Annotated[
        typing.Optional[typing.List[SnippetExtraInfoSnippetCandidateInfo]],
        FieldMetadata(alias="candidateInfo"),
        pydantic.Field(alias="candidateInfo", description="Candidates are ordered by their id."),
    ] = None
    """
    Candidates are ordered by their id.
    """

    contain_user_quotes: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="containUserQuotes"),
        pydantic.Field(
            alias="containUserQuotes", description="Indicates that the snippet candidates all contain uesr quotes."
        ),
    ] = None
    """
    Indicates that the snippet candidates all contain uesr quotes.
    """

    contain_vulgar_candidates: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="containVulgarCandidates"),
        pydantic.Field(
            alias="containVulgarCandidates", description="Indicates if there are any vulgar snippet candidates."
        ),
    ] = None
    """
    Indicates if there are any vulgar snippet candidates.
    """

    disable_ng3scoring: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableNg3Scoring"),
        pydantic.Field(
            alias="disableNg3Scoring",
            description="Indicates that SR side should disable the ng3 scoring and soly rely on the SnippetBrain scoring for selecting the final candidate. E.g. this can happen when the offline snippet generation routine is triggered.",
        ),
    ] = None
    """
    Indicates that SR side should disable the ng3 scoring and soly rely on the SnippetBrain scoring for selecting the final candidate. E.g. this can happen when the offline snippet generation routine is triggered.
    """

    disable_query_features: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableQueryFeatures"),
        pydantic.Field(
            alias="disableQueryFeatures",
            description="Indicates whether the query relevance features is disabled or not in Muppet scoring.",
        ),
    ] = None
    """
    Indicates whether the query relevance features is disabled or not in Muppet scoring.
    """

    force_leading_text_or_meta: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forceLeadingTextOrMeta"),
        pydantic.Field(
            alias="forceLeadingTextOrMeta", description="Indicates to not add any new candidates in SnippetFlow."
        ),
    ] = None
    """
    Indicates to not add any new candidates in SnippetFlow.
    """

    snippet_brain_selected_candidate_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="snippetBrainSelectedCandidateIndex"),
        pydantic.Field(
            alias="snippetBrainSelectedCandidateIndex",
            description="Snippet candidate index selected by snippet brain model. This field will get populated in SnippetFlow in superroot. go/snippets-brain",
        ),
    ] = None
    """
    Snippet candidate index selected by snippet brain model. This field will get populated in SnippetFlow in superroot. go/snippets-brain
    """

    snippetsbrain_model_info: typing_extensions.Annotated[
        typing.Optional[SnippetExtraInfoSnippetsBrainModelInfo],
        FieldMetadata(alias="snippetsbrainModelInfo"),
        pydantic.Field(
            alias="snippetsbrainModelInfo", description="SnippetsBrain model information for snippets popup debug."
        ),
    ] = None
    """
    SnippetsBrain model information for snippets popup debug.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
