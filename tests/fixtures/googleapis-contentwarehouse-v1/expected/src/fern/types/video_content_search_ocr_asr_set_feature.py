

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchOcrAsrSetFeature(UniversalBaseModel):
    normalized_word_overlap_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedWordOverlapScore"),
        pydantic.Field(
            alias="normalizedWordOverlapScore",
            description="The word_overlap_score divided by the greatest word_overlap_score for any cluster in the VideoAnchorSets.",
        ),
    ] = None
    """
    The word_overlap_score divided by the greatest word_overlap_score for any cluster in the VideoAnchorSets.
    """

    word_overlap_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="wordOverlapScore"),
        pydantic.Field(
            alias="wordOverlapScore",
            description="A score based on the number of overlapped words between the OCR and ASR for anchors in the cluster.",
        ),
    ] = None
    """
    A score based on the number of overlapped words between the OCR and ASR for anchors in the cluster.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
