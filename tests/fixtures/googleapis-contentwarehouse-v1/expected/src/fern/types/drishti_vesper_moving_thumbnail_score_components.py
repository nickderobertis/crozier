

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DrishtiVesperMovingThumbnailScoreComponents(UniversalBaseModel):
    """
    Sum of individual score components within a moving thumbnail. Used as input for weight fitting.
    """

    audience_rewind_ratio_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="audienceRewindRatioScore"),
        pydantic.Field(alias="audienceRewindRatioScore"),
    ] = None
    iconic_face_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="iconicFaceScore"), pydantic.Field(alias="iconicFaceScore")
    ] = None
    matching_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="matchingScore"), pydantic.Field(alias="matchingScore")
    ] = None
    motion_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="motionScore"), pydantic.Field(alias="motionScore")
    ] = None
    title_matching_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="titleMatchingScore"), pydantic.Field(alias="titleMatchingScore")
    ] = None
    video_thumb_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoThumbQualityScore"),
        pydantic.Field(alias="videoThumbQualityScore"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
