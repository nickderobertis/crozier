

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchSimilarityMatchInfo(UniversalBaseModel):
    instruction_start_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="instructionStartMs"),
        pydantic.Field(
            alias="instructionStartMs",
            description="The timestamp of when the first token in the token sequence is spoken in the video.",
        ),
    ] = None
    """
    The timestamp of when the first token in the token sequence is spoken in the video.
    """

    instruction_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="instructionText"),
        pydantic.Field(
            alias="instructionText",
            description="The instruction step text coming from the web document. Currently only populated for best_description_and_instruction_anchors_match_info.",
        ),
    ] = None
    """
    The instruction step text coming from the web document. Currently only populated for best_description_and_instruction_anchors_match_info.
    """

    reference_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="referenceText"),
        pydantic.Field(
            alias="referenceText",
            description="The reference text used for matching against token_sequence (e.g. description anchor text or instruction step text).",
        ),
    ] = None
    """
    The reference text used for matching against token_sequence (e.g. description anchor text or instruction step text).
    """

    reference_text_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="referenceTextTimeMs"),
        pydantic.Field(
            alias="referenceTextTimeMs",
            description="The timestamp of when the reference text is pointing in the video (e.g. this is the description anchor timestamp when reference_text is description anchor. For instruction step used as the reference, no timestamps exists and thus this field is not populated).",
        ),
    ] = None
    """
    The timestamp of when the reference text is pointing in the video (e.g. this is the description anchor timestamp when reference_text is description anchor. For instruction step used as the reference, no timestamps exists and thus this field is not populated).
    """

    scoring_method_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scoringMethodName"),
        pydantic.Field(alias="scoringMethodName", description="Similarity scorer name."),
    ] = None
    """
    Similarity scorer name.
    """

    similarity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="similarityScore"),
        pydantic.Field(
            alias="similarityScore",
            description="The similarity score given by the scoring method specified by the message scoring_method_name.",
        ),
    ] = None
    """
    The similarity score given by the scoring method specified by the message scoring_method_name.
    """

    step_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="stepIndex"),
        pydantic.Field(
            alias="stepIndex",
            description="The index of the step in HowToInstructions that this token_sequence corresponds to.",
        ),
    ] = None
    """
    The index of the step in HowToInstructions that this token_sequence corresponds to.
    """

    token_sequence: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tokenSequence"),
        pydantic.Field(alias="tokenSequence", description="The matched token sequence text in ASR."),
    ] = None
    """
    The matched token sequence text in ASR.
    """

    token_sequence_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenSequenceLength"),
        pydantic.Field(alias="tokenSequenceLength", description="The length of the tokens in the token sequence."),
    ] = None
    """
    The length of the tokens in the token sequence.
    """

    token_start_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenStartPos"),
        pydantic.Field(
            alias="tokenStartPos",
            description="The token offset of the matched token sequence from the beginning of the document.",
        ),
    ] = None
    """
    The token offset of the matched token sequence from the beginning of the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
