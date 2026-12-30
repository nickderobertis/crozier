

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchCaptionEntityAnchorSetFeatures(UniversalBaseModel):
    """
    Features and debug info for clusters of caption entity video anchors.
    """

    aggregate_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="aggregateScore"),
        pydantic.Field(
            alias="aggregateScore", description="The total score used for filtering and selecting entity sets."
        ),
    ] = None
    """
    The total score used for filtering and selecting entity sets.
    """

    cluster_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clusterSize"),
        pydantic.Field(alias="clusterSize", description="The prefiltered size of the entity set."),
    ] = None
    """
    The prefiltered size of the entity set.
    """

    entities_in_webref_entities: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entitiesInWebrefEntities"),
        pydantic.Field(
            alias="entitiesInWebrefEntities",
            description="The number of entities in the anchor set that are in the webref entities.",
        ),
    ] = None
    """
    The number of entities in the anchor set that are in the webref entities.
    """

    entity_mention_in_description_count: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="entityMentionInDescriptionCount"),
        pydantic.Field(
            alias="entityMentionInDescriptionCount",
            description="The number of anchors where the entity mention text appears in the description of the video.",
        ),
    ] = None
    """
    The number of anchors where the entity mention text appears in the description of the video.
    """

    group_cohesion: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="groupCohesion"),
        pydantic.Field(
            alias="groupCohesion", description="The average cosine similarity between hypernyms of members of the set."
        ),
    ] = None
    """
    The average cosine similarity between hypernyms of members of the set.
    """

    hypernym: typing.Optional[str] = pydantic.Field(default=None)
    """
    The most prominent hypernym across the entities in the set.
    """

    hypernym_salience: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hypernymSalience"),
        pydantic.Field(alias="hypernymSalience", description="The salience of the best hypernym for the set."),
    ] = None
    """
    The salience of the best hypernym for the set.
    """

    median_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianMentions"),
        pydantic.Field(
            alias="medianMentions",
            description="Median number of times any member of the set was mentioned in the ASR transcript.",
        ),
    ] = None
    """
    Median number of times any member of the set was mentioned in the ASR transcript.
    """

    mention_salience: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mentionSalience"),
        pydantic.Field(
            alias="mentionSalience", description="Mentions divided by the total number of entity mentions in the video."
        ),
    ] = None
    """
    Mentions divided by the total number of entity mentions in the video.
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    Salience of the set computed by aggregating the hypernyms from each member and calculating the cosine similarity with the salient terms.
    """

    top_hypernym: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="topHypernym"),
        pydantic.Field(alias="topHypernym", description="The top N hypernyms for the entities in the set."),
    ] = None
    """
    The top N hypernyms for the entities in the set.
    """

    total_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalMentions"),
        pydantic.Field(
            alias="totalMentions",
            description="Number of times any member of the group was mentioned in the ASR transcript.",
        ),
    ] = None
    """
    Number of times any member of the group was mentioned in the ASR transcript.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
