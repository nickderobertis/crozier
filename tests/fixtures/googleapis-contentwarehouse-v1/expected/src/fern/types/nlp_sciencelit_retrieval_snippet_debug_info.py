

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSciencelitRetrievalSnippetDebugInfo(UniversalBaseModel):
    """
    Returned by Delver API in Snippet.debug_info.
    """

    gold_highlight_sentence_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="goldHighlightSentenceIndices"),
        pydantic.Field(
            alias="goldHighlightSentenceIndices",
            description="Which highlights have sentence overlap with gold snippets. Not ordered. Might only be set for the first gold highlight.",
        ),
    ] = None
    """
    Which highlights have sentence overlap with gold snippets. Not ordered. Might only be set for the first gold highlight.
    """

    highlight_idx_to_overlap: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="highlightIdxToOverlap"),
        pydantic.Field(
            alias="highlightIdxToOverlap",
            description="Map of highlight index to best overlap with any gold snippet [0,1].",
        ),
    ] = None
    """
    Map of highlight index to best overlap with any gold snippet [0,1].
    """

    highlight_idx_to_sentence_overlap: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="highlightIdxToSentenceOverlap"),
        pydantic.Field(
            alias="highlightIdxToSentenceOverlap",
            description="Map of highlight index to best overlap with any gold sentence [0,1].",
        ),
    ] = None
    """
    Map of highlight index to best overlap with any gold sentence [0,1].
    """

    is_gold: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGold"),
        pydantic.Field(
            alias="isGold",
            description="Not set by server; only used by certain evals. Might only be set for the first gold snippet.",
        ),
    ] = None
    """
    Not set by server; only used by certain evals. Might only be set for the first gold snippet.
    """

    offset_within_section: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="offsetWithinSection"),
        pydantic.Field(
            alias="offsetWithinSection",
            description="Byte index of text within the full section text (or within title).",
        ),
    ] = None
    """
    Byte index of text within the full section text (or within title).
    """

    section_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sectionIndex"),
        pydantic.Field(alias="sectionIndex", description="Section within the document. -1 if title."),
    ] = None
    """
    Section within the document. -1 if title.
    """

    section_ir_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sectionIrScore"),
        pydantic.Field(alias="sectionIrScore", description="IR score of the section the snippet is coming from."),
    ] = None
    """
    IR score of the section the snippet is coming from.
    """

    snippet_bleu_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetBleuScore"),
        pydantic.Field(alias="snippetBleuScore", description="BLEU score for the entire snippet."),
    ] = None
    """
    BLEU score for the entire snippet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
