

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_youtube_comments_ranking_ctr_metrics_measure_window import (
    VideoYoutubeCommentsRankingCtrMetricsMeasureWindow,
)


class VideoYoutubeCommentsRankingCtrMetrics(UniversalBaseModel):
    """
    Used for stanza KV pair. Next tag: 7.
    """

    downvotes: typing.Optional[str] = None
    impressions: typing.Optional[str] = None
    measure_window: typing_extensions.Annotated[
        typing.Optional[VideoYoutubeCommentsRankingCtrMetricsMeasureWindow],
        FieldMetadata(alias="measureWindow"),
        pydantic.Field(alias="measureWindow"),
    ] = None
    teaser_clicks: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="teaserClicks"), pydantic.Field(alias="teaserClicks")
    ] = None
    teaser_impressions: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="teaserImpressions"), pydantic.Field(alias="teaserImpressions")
    ] = None
    upvotes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
