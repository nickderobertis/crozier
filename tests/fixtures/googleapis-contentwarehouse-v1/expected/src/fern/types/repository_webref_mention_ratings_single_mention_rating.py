

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mention_ratings_single_mention_rating_mention_match import (
    RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch,
)
from .repository_webref_mention_ratings_single_mention_rating_mention_relevant import (
    RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant,
)
from .repository_webref_mention_ratings_single_mention_rating_phrase_refer import (
    RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer,
)
from .repository_webref_mention_ratings_single_mention_rating_rating_source import (
    RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource,
)
from .repository_webref_mention_ratings_single_mention_rating_topic_mentioned_in_result_item import (
    RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem,
)
from .repository_webref_task_data import RepositoryWebrefTaskData


class RepositoryWebrefMentionRatingsSingleMentionRating(UniversalBaseModel):
    """
    Next available tag: 11
    """

    is_correct_range: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCorrectRange"),
        pydantic.Field(
            alias="isCorrectRange",
            description="Set for mentions got from the new topicality template. True if the raters checked this range as being a good range for the entity. If the range is not correct we demote the mention score. This field is only used in template version V1. From template version V2 and forward it is now set via phrase_refer.",
        ),
    ] = None
    """
    Set for mentions got from the new topicality template. True if the raters checked this range as being a good range for the entity. If the range is not correct we demote the mention score. This field is only used in template version V1. From template version V2 and forward it is now set via phrase_refer.
    """

    mention_match: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch],
        FieldMetadata(alias="mentionMatch"),
        pydantic.Field(alias="mentionMatch"),
    ] = None
    mention_relevant: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant],
        FieldMetadata(alias="mentionRelevant"),
        pydantic.Field(alias="mentionRelevant"),
    ] = None
    phrase_refer: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer],
        FieldMetadata(alias="phraseRefer"),
        pydantic.Field(alias="phraseRefer"),
    ] = None
    rater_can_understand_topic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="raterCanUnderstandTopic"),
        pydantic.Field(alias="raterCanUnderstandTopic", description="Whether rater can understand the topic."),
    ] = None
    """
    Whether rater can understand the topic.
    """

    rating_source: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource],
        FieldMetadata(alias="ratingSource"),
        pydantic.Field(
            alias="ratingSource", description="The source of the rating, possibly a golden set external to EWOK."
        ),
    ] = None
    """
    The source of the rating, possibly a golden set external to EWOK.
    """

    result_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="resultCount"), pydantic.Field(alias="resultCount")
    ] = None
    task_data: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefTaskData], FieldMetadata(alias="taskData"), pydantic.Field(alias="taskData")
    ] = None
    topic_mentioned_in_result: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem]],
        FieldMetadata(alias="topicMentionedInResult"),
        pydantic.Field(alias="topicMentionedInResult"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
