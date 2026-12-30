

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchOcrDescriptionTrainingDataSetFeatures(UniversalBaseModel):
    """
    Metadata about the join of description anchors and OCR data for a set of description anchors.
    """

    max_edit_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxEditDistance"),
        pydantic.Field(
            alias="maxEditDistance",
            description="The max edit distance of any description anchor to its closest OCR text.",
        ),
    ] = None
    """
    The max edit distance of any description anchor to its closest OCR text.
    """

    max_edit_distance_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxEditDistanceRatio"),
        pydantic.Field(
            alias="maxEditDistanceRatio",
            description="The maximum of (edit distance of any description anchor to its closest OCR text over description anchor label length).",
        ),
    ] = None
    """
    The maximum of (edit distance of any description anchor to its closest OCR text over description anchor label length).
    """

    median_edit_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianEditDistance"),
        pydantic.Field(
            alias="medianEditDistance",
            description="The median edit distance of any description anchor to its closest OCR text.",
        ),
    ] = None
    """
    The median edit distance of any description anchor to its closest OCR text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
