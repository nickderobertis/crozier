

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPerDocRelevanceRatingTopicIsChain(enum.StrEnum):
    """
    Whether the topic is about a business chain.
    """

    TOPIC_IS_ABOUT_CHAIN_NONE = "TOPIC_IS_ABOUT_CHAIN_NONE"
    CHAIN_SPECIFIC_LOCATION = "CHAIN_SPECIFIC_LOCATION"
    CHAIN_ENTITY = "CHAIN_ENTITY"
    NOT_CHAIN = "NOT_CHAIN"
    UNSURE = "UNSURE"

    def visit(
        self,
        topic_is_about_chain_none: typing.Callable[[], T_Result],
        chain_specific_location: typing.Callable[[], T_Result],
        chain_entity: typing.Callable[[], T_Result],
        not_chain: typing.Callable[[], T_Result],
        unsure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPerDocRelevanceRatingTopicIsChain.TOPIC_IS_ABOUT_CHAIN_NONE:
            return topic_is_about_chain_none()
        if self is RepositoryWebrefPerDocRelevanceRatingTopicIsChain.CHAIN_SPECIFIC_LOCATION:
            return chain_specific_location()
        if self is RepositoryWebrefPerDocRelevanceRatingTopicIsChain.CHAIN_ENTITY:
            return chain_entity()
        if self is RepositoryWebrefPerDocRelevanceRatingTopicIsChain.NOT_CHAIN:
            return not_chain()
        if self is RepositoryWebrefPerDocRelevanceRatingTopicIsChain.UNSURE:
            return unsure()
