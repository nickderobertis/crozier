

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchAnchorCommonFeatureSetLabelSpanTimestamp(UniversalBaseModel):
    """
    When an anchor label has a long duration (for example, labels that contain multiple sentences), this field stores the mapping between label segments and the start time.
    """

    asr_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="asrConfidence"),
        pydantic.Field(alias="asrConfidence", description="The ASR confidence for the label span, if available."),
    ] = None
    """
    The ASR confidence for the label span, if available.
    """

    is_sentence_start: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSentenceStart"),
        pydantic.Field(
            alias="isSentenceStart", description="Whether or not this token is the first token in a sentence."
        ),
    ] = None
    """
    Whether or not this token is the first token in a sentence.
    """

    label_begin_char_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="labelBeginCharIndex"),
        pydantic.Field(
            alias="labelBeginCharIndex",
            description="The character index range for the span. The end index is exclusive.",
        ),
    ] = None
    """
    The character index range for the span. The end index is exclusive.
    """

    label_end_char_index: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labelEndCharIndex"), pydantic.Field(alias="labelEndCharIndex")
    ] = None
    time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeMs"),
        pydantic.Field(alias="timeMs", description="The time of the span."),
    ] = None
    """
    The time of the span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
