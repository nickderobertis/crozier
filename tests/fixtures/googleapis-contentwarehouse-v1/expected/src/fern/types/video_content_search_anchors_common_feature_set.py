

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats


class VideoContentSearchAnchorsCommonFeatureSet(UniversalBaseModel):
    """
    Contains anchor set level features that apply to all anchor types.
    """

    dolphin_descriptiveness_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="dolphinDescriptivenessStats"),
        pydantic.Field(
            alias="dolphinDescriptivenessStats",
            description="A summary of the Dolphin descriptiveness scores of the anchors in the set.",
        ),
    ] = None
    """
    A summary of the Dolphin descriptiveness scores of the anchors in the set.
    """

    dolphin_usefulness_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="dolphinUsefulnessStats"),
        pydantic.Field(
            alias="dolphinUsefulnessStats",
            description="A summary of the Dolphin usefulness scores of the anchors in the set.",
        ),
    ] = None
    """
    A summary of the Dolphin usefulness scores of the anchors in the set.
    """

    mum_descriptiveness_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="mumDescriptivenessStats"),
        pydantic.Field(
            alias="mumDescriptivenessStats",
            description="A summary of the MUM descriptiveness scores of the anchors in the set.",
        ),
    ] = None
    """
    A summary of the MUM descriptiveness scores of the anchors in the set.
    """

    mum_usefulness_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="mumUsefulnessStats"),
        pydantic.Field(
            alias="mumUsefulnessStats", description="A summary of the MUM usefulness scores of the anchors in the set."
        ),
    ] = None
    """
    A summary of the MUM usefulness scores of the anchors in the set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
