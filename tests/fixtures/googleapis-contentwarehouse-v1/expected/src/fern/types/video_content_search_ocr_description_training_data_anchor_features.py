

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchOcrDescriptionTrainingDataAnchorFeatures(UniversalBaseModel):
    """
    Metadata about the join of description anchors and OCR data which is used to build training data.
    """

    edit_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="editDistance"),
        pydantic.Field(
            alias="editDistance", description="The string edit distance from the anchor label to the nearest OCR text."
        ),
    ] = None
    """
    The string edit distance from the anchor label to the nearest OCR text.
    """

    edit_distance_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="editDistanceRatio"),
        pydantic.Field(
            alias="editDistanceRatio", description="edit_distance over the description anchor's label length."
        ),
    ] = None
    """
    edit_distance over the description anchor's label length.
    """

    matched_description_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedDescriptionText"),
        pydantic.Field(
            alias="matchedDescriptionText", description="The description anchor text used for matching to OCR text."
        ),
    ] = None
    """
    The description anchor text used for matching to OCR text.
    """

    matched_frame_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedFrameTimeMs"),
        pydantic.Field(
            alias="matchedFrameTimeMs",
            description="The time of the selected OCR frame in ms. The best frame in a window around the target description anchor will be selected.",
        ),
    ] = None
    """
    The time of the selected OCR frame in ms. The best frame in a window around the target description anchor will be selected.
    """

    matched_ocr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedOcrText"),
        pydantic.Field(
            alias="matchedOcrText",
            description="The OCR text that was the best match for the nearby description anchor.",
        ),
    ] = None
    """
    The OCR text that was the best match for the nearby description anchor.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
