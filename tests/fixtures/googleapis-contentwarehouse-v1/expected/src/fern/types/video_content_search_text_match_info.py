

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchTextMatchInfo(UniversalBaseModel):
    duration_to_predicted_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="durationToPredictedTimeMs"),
        pydantic.Field(
            alias="durationToPredictedTimeMs",
            description="The time gap of the matched_time_ms from the predicted timestamp of when this anchor should appear in the video.",
        ),
    ] = None
    """
    The time gap of the matched_time_ms from the predicted timestamp of when this anchor should appear in the video.
    """

    match_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchScore"),
        pydantic.Field(
            alias="matchScore", description="The float similarty score from the anchor label to matched_asr_text."
        ),
    ] = None
    """
    The float similarty score from the anchor label to matched_asr_text.
    """

    matched_asr_start_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedAsrStartPos"),
        pydantic.Field(
            alias="matchedAsrStartPos",
            description="The start token offset from the beginning of ASR where matched_asr_text starts.",
        ),
    ] = None
    """
    The start token offset from the beginning of ASR where matched_asr_text starts.
    """

    matched_asr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedAsrText"),
        pydantic.Field(
            alias="matchedAsrText", description="The ASR text that was a candidate match for the list anchor."
        ),
    ] = None
    """
    The ASR text that was a candidate match for the list anchor.
    """

    matched_asr_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedAsrTimeMs"),
        pydantic.Field(
            alias="matchedAsrTimeMs", description="The timestamp of the matched ASR in the video in milliseconds."
        ),
    ] = None
    """
    The timestamp of the matched ASR in the video in milliseconds.
    """

    matched_asr_time_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchedAsrTimeRatio"),
        pydantic.Field(
            alias="matchedAsrTimeRatio",
            description="The ratio of the matched_asr_time_ms over the total duration of the video.",
        ),
    ] = None
    """
    The ratio of the matched_asr_time_ms over the total duration of the video.
    """

    matched_asr_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedAsrTokenCount"),
        pydantic.Field(alias="matchedAsrTokenCount", description="The number of tokens in matched_asr_text"),
    ] = None
    """
    The number of tokens in matched_asr_text
    """

    matched_description_item_index_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchedDescriptionItemIndexRatio"),
        pydantic.Field(
            alias="matchedDescriptionItemIndexRatio",
            description="The ratio of the video description item index this match corresponds to over the total number of list description items for the video.",
        ),
    ] = None
    """
    The ratio of the video description item index this match corresponds to over the total number of list description items for the video.
    """

    matched_description_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedDescriptionText"),
        pydantic.Field(
            alias="matchedDescriptionText",
            description="The video description text matched with the ASR that's used as the anchor label.",
        ),
    ] = None
    """
    The video description text matched with the ASR that's used as the anchor label.
    """

    matched_description_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedDescriptionTokenCount"),
        pydantic.Field(
            alias="matchedDescriptionTokenCount", description="The number of tokens in matched_description_text."
        ),
    ] = None
    """
    The number of tokens in matched_description_text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
