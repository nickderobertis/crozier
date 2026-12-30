

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .superroot_podcasts_recommendations_podcast_recs_features import (
    SuperrootPodcastsRecommendationsPodcastRecsFeatures,
)


class NlpSemanticParsingModelsMediaPodcastInfo(UniversalBaseModel):
    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(
            alias="clusterId",
            description="An internal identifier for the wernicke database that identifies a cluster of multiple sources for a particular podcast.",
        ),
    ] = None
    """
    An internal identifier for the wernicke database that identifies a cluster of multiple sources for a particular podcast.
    """

    episode_guid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="episodeGuid"),
        pydantic.Field(alias="episodeGuid", description="GUID of the given podcast episode."),
    ] = None
    """
    GUID of the given podcast episode.
    """

    feed_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="feedUrl"),
        pydantic.Field(alias="feedUrl", description="The url for the rss feed providing this podcast."),
    ] = None
    """
    The url for the rss feed providing this podcast.
    """

    podcast_recs_features: typing_extensions.Annotated[
        typing.Optional[SuperrootPodcastsRecommendationsPodcastRecsFeatures],
        FieldMetadata(alias="podcastRecsFeatures"),
        pydantic.Field(
            alias="podcastRecsFeatures",
            description="Podcast recommendations features. These features are used to train models for reranking podcast recommendations. Full list of features: http://shortn/_bg6NvzYs6F This won't be sent to clients. It will only be annotated for crust results",
        ),
    ] = None
    """
    Podcast recommendations features. These features are used to train models for reranking podcast recommendations. Full list of features: http://shortn/_bg6NvzYs6F This won't be sent to clients. It will only be annotated for crust results
    """

    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
