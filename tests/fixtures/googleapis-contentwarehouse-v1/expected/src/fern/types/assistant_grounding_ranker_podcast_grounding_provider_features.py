

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantGroundingRankerPodcastGroundingProviderFeatures(UniversalBaseModel):
    """
    Features to be extracted from Podcast GP for ranking in HGR. Next ID: 7
    """

    is_exclusive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExclusive"),
        pydantic.Field(alias="isExclusive", description="Whether the podcast is exclusive to a provider a not."),
    ] = None
    """
    Whether the podcast is exclusive to a provider a not.
    """

    podcast_listeners_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="podcastListenersCount"),
        pydantic.Field(
            alias="podcastListenersCount",
            description="The count of the unique users that listened to the podcast in the last 28 days.",
        ),
    ] = None
    """
    The count of the unique users that listened to the podcast in the last 28 days.
    """

    popularity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="popularityScore"),
        pydantic.Field(
            alias="popularityScore", description="Provider popularity score. More details are here go/ps-to-kg."
        ),
    ] = None
    """
    Provider popularity score. More details are here go/ps-to-kg.
    """

    scubed_ng3model_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scubedNg3ModelScore"),
        pydantic.Field(alias="scubedNg3ModelScore", description="The relevance score from Scubed."),
    ] = None
    """
    The relevance score from Scubed.
    """

    scubed_tstar_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scubedTstarScore"),
        pydantic.Field(
            alias="scubedTstarScore", description="Tstar score is a signal that indicates the quality of the entity."
        ),
    ] = None
    """
    Tstar score is a signal that indicates the quality of the entity.
    """

    youtube_confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="youtubeConfidenceScore"),
        pydantic.Field(
            alias="youtubeConfidenceScore",
            description="This score is in the range [0.0, 1.0] and is used for cross-backend (e.g., YT vs another Music/Podcast service provider) ranking and scoring. 0.0 means no confidence and 1.0 means full confidence.",
        ),
    ] = None
    """
    This score is in the range [0.0, 1.0] and is used for cross-backend (e.g., YT vs another Music/Podcast service provider) ranking and scoring. 0.0 means no confidence and 1.0 means full confidence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
