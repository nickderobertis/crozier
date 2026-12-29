

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_similarity_match_info import VideoContentSearchSimilarityMatchInfo


class VideoContentSearchInstructionTrainingDataAnchorFeatures(UniversalBaseModel):
    """
    Anchor-level metadata about the instruction anchors. Each instruction passage anchor can contain multiple instruction steps and multiple description anchors and thus the following fields are defined as repeated.
    """

    best_asr_and_description_anchors_match_info: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchSimilarityMatchInfo]],
        FieldMetadata(alias="bestAsrAndDescriptionAnchorsMatchInfo"),
        pydantic.Field(
            alias="bestAsrAndDescriptionAnchorsMatchInfo",
            description="The match info about the description anchor matches with the ASR n-grams in the instruction passage. Each element represents the best match between a given description anchor and all qualified n-grams within the passage.",
        ),
    ] = None
    """
    The match info about the description anchor matches with the ASR n-grams in the instruction passage. Each element represents the best match between a given description anchor and all qualified n-grams within the passage.
    """

    best_description_and_instruction_anchors_match_info: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchSimilarityMatchInfo]],
        FieldMetadata(alias="bestDescriptionAndInstructionAnchorsMatchInfo"),
        pydantic.Field(
            alias="bestDescriptionAndInstructionAnchorsMatchInfo",
            description="The match info about the description anchor matches with the instruction anchors in a instruction passage. Each element represents the best match between a given description anchor and all the instruction anchors in the passage.",
        ),
    ] = None
    """
    The match info about the description anchor matches with the instruction anchors in a instruction passage. Each element represents the best match between a given description anchor and all the instruction anchors in the passage.
    """

    instruction_anchors_match_info: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchSimilarityMatchInfo]],
        FieldMetadata(alias="instructionAnchorsMatchInfo"),
        pydantic.Field(
            alias="instructionAnchorsMatchInfo",
            description="The match info about the instruction steps matches with the ASR. Each instruction step corresponds to a step extracted from a web doc. Each instruction passage can contain multiple instruction step matches thus the repeated field.",
        ),
    ] = None
    """
    The match info about the instruction steps matches with the ASR. Each instruction step corresponds to a step extracted from a web doc. Each instruction passage can contain multiple instruction step matches thus the repeated field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
