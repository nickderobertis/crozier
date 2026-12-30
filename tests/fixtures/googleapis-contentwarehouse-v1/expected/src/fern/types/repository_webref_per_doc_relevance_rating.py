

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_per_doc_relevance_rating_content_relevant import (
    RepositoryWebrefPerDocRelevanceRatingContentRelevant,
)
from .repository_webref_per_doc_relevance_rating_page_is_about_chain import (
    RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain,
)
from .repository_webref_per_doc_relevance_rating_topic_is_chain import RepositoryWebrefPerDocRelevanceRatingTopicIsChain
from .repository_webref_task_details import RepositoryWebrefTaskDetails


class RepositoryWebrefPerDocRelevanceRating(UniversalBaseModel):
    """
    Per document ratings relevance ratings. Next id: 21.
    """

    content_relevant: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPerDocRelevanceRatingContentRelevant],
        FieldMetadata(alias="contentRelevant"),
        pydantic.Field(alias="contentRelevant"),
    ] = None
    display_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayString"),
        pydantic.Field(
            alias="displayString",
            description="How this rating is displayed in the evals, pre-computed from the other fields.",
        ),
    ] = None
    """
    How this rating is displayed in the evals, pre-computed from the other fields.
    """

    furball_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="furballUrl"),
        pydantic.Field(
            alias="furballUrl",
            description="The url of the ewok task that resulted in this rating. Example: https://furball.corp.google.com/project/view-item?itemId=1&projectId=2",
        ),
    ] = None
    """
    The url of the ewok task that resulted in this rating. Example: https://furball.corp.google.com/project/view-item?itemId=1&projectId=2
    """

    item_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="itemId"), pydantic.Field(alias="itemId")
    ] = None
    page_is_about_chain: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain],
        FieldMetadata(alias="pageIsAboutChain"),
        pydantic.Field(alias="pageIsAboutChain", description="If the topic is about a business chain, whether the"),
    ] = None
    """
    If the topic is about a business chain, whether the
    """

    project_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="projectId"),
        pydantic.Field(
            alias="projectId",
            description="Metadata for task-level ratings. Not filled for aggregated doc-level ratings. ",
        ),
    ] = None
    """
    Metadata for task-level ratings. Not filled for aggregated doc-level ratings. 
    """

    rater_can_understand_topic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="raterCanUnderstandTopic"),
        pydantic.Field(alias="raterCanUnderstandTopic", description="Whether rater can understand the topic."),
    ] = None
    """
    Whether rater can understand the topic.
    """

    task_details: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefTaskDetails],
        FieldMetadata(alias="taskDetails"),
        pydantic.Field(alias="taskDetails"),
    ] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None
    topic_is_chain: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPerDocRelevanceRatingTopicIsChain],
        FieldMetadata(alias="topicIsChain"),
        pydantic.Field(alias="topicIsChain", description="Whether the topic is about a business chain."),
    ] = None
    """
    Whether the topic is about a business chain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
