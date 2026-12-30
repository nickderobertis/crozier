

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_language_combination_language import GoodocLanguageCombinationLanguage
from .video_content_search_ocr_asr_feature import VideoContentSearchOcrAsrFeature


class VideoContentSearchOnScreenTextFeature(UniversalBaseModel):
    """
    Keep feature values which are useful to filter titles, labels.
    """

    average_angle: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageAngle"),
        pydantic.Field(alias="averageAngle", description="The average of rotation angles (degree) of texts."),
    ] = None
    """
    The average of rotation angles (degree) of texts.
    """

    average_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageConfidence"),
        pydantic.Field(alias="averageConfidence", description="Average value of confidence."),
    ] = None
    """
    Average value of confidence.
    """

    average_fontsize: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageFontsize"),
        pydantic.Field(
            alias="averageFontsize",
            description="Font size or weight information. This is extracted from internal message, so may not be available in future.",
        ),
    ] = None
    """
    Font size or weight information. This is extracted from internal message, so may not be available in future.
    """

    average_fontweight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="averageFontweight"), pydantic.Field(alias="averageFontweight")
    ] = None
    average_height_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="averageHeightRatio"), pydantic.Field(alias="averageHeightRatio")
    ] = None
    background_blue: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="backgroundBlue"), pydantic.Field(alias="backgroundBlue")
    ] = None
    background_gray: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="backgroundGray"), pydantic.Field(alias="backgroundGray")
    ] = None
    background_green: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="backgroundGreen"), pydantic.Field(alias="backgroundGreen")
    ] = None
    background_red: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="backgroundRed"), pydantic.Field(alias="backgroundRed")
    ] = None
    box_height_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="boxHeightRatio"), pydantic.Field(alias="boxHeightRatio")
    ] = None
    box_width_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="boxWidthRatio"),
        pydantic.Field(
            alias="boxWidthRatio",
            description="Box width and height ratio, against to the frame size, so the value range is [0, 1]. If this text feature consists of multiple text boxes, the box width / height is a union of each text box.",
        ),
    ] = None
    """
    Box width and height ratio, against to the frame size, so the value range is [0, 1]. If this text feature consists of multiple text boxes, the box width / height is a union of each text box.
    """

    center_horizontal_position_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="centerHorizontalPositionRatio"),
        pydantic.Field(
            alias="centerHorizontalPositionRatio",
            description="Horizontal position of the center of this text, by ratio [0.0, 1.0].",
        ),
    ] = None
    """
    Horizontal position of the center of this text, by ratio [0.0, 1.0].
    """

    center_vertical_position_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="centerVerticalPositionRatio"),
        pydantic.Field(
            alias="centerVerticalPositionRatio",
            description="Vertical position of the center of this text, by ratio [0.0, 1.0].",
        ),
    ] = None
    """
    Vertical position of the center of this text, by ratio [0.0, 1.0].
    """

    counting_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="countingNumber"),
        pydantic.Field(alias="countingNumber", description="Counting number in this anchor's original label."),
    ] = None
    """
    Counting number in this anchor's original label.
    """

    counting_number_ooo_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="countingNumberOooRatio"),
        pydantic.Field(
            alias="countingNumberOooRatio",
            description="# of numbered anchors that are not out-of-order / # of all the numbered anchors. If no counting number is detected, this will be empty.",
        ),
    ] = None
    """
    # of numbered anchors that are not out-of-order / # of all the numbered anchors. If no counting number is detected, this will be empty.
    """

    counting_number_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countingNumberPrefix"),
        pydantic.Field(
            alias="countingNumberPrefix",
            description="Prefix for counting number in this anchor's label. If no counting number is detected, this will be empty.",
        ),
    ] = None
    """
    Prefix for counting number in this anchor's label. If no counting number is detected, this will be empty.
    """

    counting_number_suffix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countingNumberSuffix"),
        pydantic.Field(
            alias="countingNumberSuffix",
            description="Suffix for counting number in this anchor's label. If no counting number is detected, this will be empty.",
        ),
    ] = None
    """
    Suffix for counting number in this anchor's label. If no counting number is detected, this will be empty.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(alias="durationMs", description="Duration time in millisec."),
    ] = None
    """
    Duration time in millisec.
    """

    foreground_blue: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="foregroundBlue"), pydantic.Field(alias="foregroundBlue")
    ] = None
    foreground_gray: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="foregroundGray"),
        pydantic.Field(
            alias="foregroundGray",
            description="Color information, normalized to [0-1]. This color information is extracted from the largest word in the line entities of PageLayout message. See goodoc::PageLayoutEntity::Colors for details.",
        ),
    ] = None
    """
    Color information, normalized to [0-1]. This color information is extracted from the largest word in the line entities of PageLayout message. See goodoc::PageLayoutEntity::Colors for details.
    """

    foreground_green: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="foregroundGreen"), pydantic.Field(alias="foregroundGreen")
    ] = None
    foreground_red: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="foregroundRed"), pydantic.Field(alias="foregroundRed")
    ] = None
    had_url_in_label: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hadUrlInLabel"),
        pydantic.Field(
            alias="hadUrlInLabel",
            description="Whether or not this anchor had URL in its label before the label fixing step.",
        ),
    ] = None
    """
    Whether or not this anchor had URL in its label before the label fixing step.
    """

    handwritten_text_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="handwrittenTextRatio"),
        pydantic.Field(
            alias="handwrittenTextRatio",
            description="# of LINE entities that are recognized as handwritten texts over # of merged LINE entities.",
        ),
    ] = None
    """
    # of LINE entities that are recognized as handwritten texts over # of merged LINE entities.
    """

    is_counting_number_ooo: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCountingNumberOoo"),
        pydantic.Field(
            alias="isCountingNumberOoo",
            description="Whether or not the counting number in this anchor's label is out-of-order. If no counting number is detected, this will be empty.",
        ),
    ] = None
    """
    Whether or not the counting number in this anchor's label is out-of-order. If no counting number is detected, this will be empty.
    """

    languages: typing.Optional[typing.List[GoodocLanguageCombinationLanguage]] = pydantic.Field(default=None)
    """
    Languages predicted by OCR. "repeated" is employed for this field because LINE entities of PageLayout message are sometimes annotated with multiple languages, and also two VideoAnchor that are annotated with different languages can be merged into one VideoAnchor. When two VideoAnchor are merged into one, the weight field values of the new VideoAnchor will be the average of weight field values weighted by merged_line_count.
    """

    left_position_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="leftPositionRatio"),
        pydantic.Field(alias="leftPositionRatio", description="Left position of this text, by ratio [0, 1]."),
    ] = None
    """
    Left position of this text, by ratio [0, 1].
    """

    median_clustering_distance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="medianClusteringDistance"),
        pydantic.Field(
            alias="medianClusteringDistance",
            description="The median distance between this anchor and other anchors in the cluster. The way the distance is calculated will vary depending on the clustering method.",
        ),
    ] = None
    """
    The median distance between this anchor and other anchors in the cluster. The way the distance is calculated will vary depending on the clustering method.
    """

    merged_line_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mergedLineCount"),
        pydantic.Field(alias="mergedLineCount", description="The number of LINE entities used for this text."),
    ] = None
    """
    The number of LINE entities used for this text.
    """

    n_texts_in_same_frame: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nTextsInSameFrame"),
        pydantic.Field(
            alias="nTextsInSameFrame",
            description="# of OCR texts that appear in the same frame. If duration of this OCR text is not zero, the maximum number among multiple frames where this OCR text appears is set to this field.",
        ),
    ] = None
    """
    # of OCR texts that appear in the same frame. If duration of this OCR text is not zero, the maximum number among multiple frames where this OCR text appears is set to this field.
    """

    occurrence_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="occurrenceCount"),
        pydantic.Field(
            alias="occurrenceCount",
            description="The number of OCR texts that have the same text among temporally-merged OCR texts.",
        ),
    ] = None
    """
    The number of OCR texts that have the same text among temporally-merged OCR texts.
    """

    occurrence_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="occurrenceRatio"),
        pydantic.Field(
            alias="occurrenceRatio", description="occurrence_count over the number of anchors merged to this anchor."
        ),
    ] = None
    """
    occurrence_count over the number of anchors merged to this anchor.
    """

    ocr_asr_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOcrAsrFeature],
        FieldMetadata(alias="ocrAsrFeature"),
        pydantic.Field(alias="ocrAsrFeature", description="Features for the overlap between OCR and ASR."),
    ] = None
    """
    Features for the overlap between OCR and ASR.
    """

    original_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalLabel"),
        pydantic.Field(
            alias="originalLabel", description="The label this VideoAnchor originally had before label clearning steps."
        ),
    ] = None
    """
    The label this VideoAnchor originally had before label clearning steps.
    """

    relative_shot_time_ms_posterior_to_end_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relativeShotTimeMsPosteriorToEndTime"),
        pydantic.Field(alias="relativeShotTimeMsPosteriorToEndTime"),
    ] = None
    relative_shot_time_ms_posterior_to_start_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relativeShotTimeMsPosteriorToStartTime"),
        pydantic.Field(alias="relativeShotTimeMsPosteriorToStartTime"),
    ] = None
    relative_shot_time_ms_prior_to_end_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relativeShotTimeMsPriorToEndTime"),
        pydantic.Field(alias="relativeShotTimeMsPriorToEndTime"),
    ] = None
    relative_shot_time_ms_prior_to_start_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relativeShotTimeMsPriorToStartTime"),
        pydantic.Field(
            alias="relativeShotTimeMsPriorToStartTime",
            description="Shot boundary time nearest to OnScreenText's start and end time. The time is relative to each OnScreenText's start / end time (ex. -1 means shot time exists prior to the start / end time). If shot time and start/end time is the same, 0 is set in 'prior' field. If no shot info is available, the below fields are not set.",
        ),
    ] = None
    """
    Shot boundary time nearest to OnScreenText's start and end time. The time is relative to each OnScreenText's start / end time (ex. -1 means shot time exists prior to the start / end time). If shot time and start/end time is the same, 0 is set in 'prior' field. If no shot info is available, the below fields are not set.
    """

    shot_info_count_during_text: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="shotInfoCountDuringText"),
        pydantic.Field(alias="shotInfoCountDuringText"),
    ] = None
    top_ocr_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topOcrLanguage"),
        pydantic.Field(alias="topOcrLanguage", description="OCR language that has the highest weight."),
    ] = None
    """
    OCR language that has the highest weight.
    """

    top_position_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="topPositionRatio"),
        pydantic.Field(
            alias="topPositionRatio",
            description="Note that top-left position is (0, 0) for position values. Top position of this text, by ratio [0, 1].",
        ),
    ] = None
    """
    Note that top-left position is (0, 0) for position values. Top position of this text, by ratio [0, 1].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
