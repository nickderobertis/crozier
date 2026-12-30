

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats


class VideoContentSearchCaptionSpanAnchorSetFeatures(UniversalBaseModel):
    anchor_set_dolphin_score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="anchorSetDolphinScoreStats"),
        pydantic.Field(
            alias="anchorSetDolphinScoreStats", description="A summary of the dolphin scores over the anchor set."
        ),
    ] = None
    """
    A summary of the dolphin scores over the anchor set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
