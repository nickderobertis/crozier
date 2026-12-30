

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain(enum.StrEnum):
    """
    If the topic is about a business chain, whether the
    """

    PAGE_IS_ABOUT_CHAIN_NONE = "PAGE_IS_ABOUT_CHAIN_NONE"
    NOT_SAME_CHAIN_AS_TOPIC = "NOT_SAME_CHAIN_AS_TOPIC"
    ALL_LOCATIONS_OF_TOPIC_CHAIN = "ALL_LOCATIONS_OF_TOPIC_CHAIN"
    SEVERAL_LOCATIONS_OF_TOPIC_CHAIN = "SEVERAL_LOCATIONS_OF_TOPIC_CHAIN"
    EXACT_LOCATION_OF_TOPIC_CHAIN = "EXACT_LOCATION_OF_TOPIC_CHAIN"
    DIFFERENT_LOCATION_OF_TOPIC_CHAIN = "DIFFERENT_LOCATION_OF_TOPIC_CHAIN"

    def visit(
        self,
        page_is_about_chain_none: typing.Callable[[], T_Result],
        not_same_chain_as_topic: typing.Callable[[], T_Result],
        all_locations_of_topic_chain: typing.Callable[[], T_Result],
        several_locations_of_topic_chain: typing.Callable[[], T_Result],
        exact_location_of_topic_chain: typing.Callable[[], T_Result],
        different_location_of_topic_chain: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.PAGE_IS_ABOUT_CHAIN_NONE:
            return page_is_about_chain_none()
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.NOT_SAME_CHAIN_AS_TOPIC:
            return not_same_chain_as_topic()
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.ALL_LOCATIONS_OF_TOPIC_CHAIN:
            return all_locations_of_topic_chain()
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.SEVERAL_LOCATIONS_OF_TOPIC_CHAIN:
            return several_locations_of_topic_chain()
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.EXACT_LOCATION_OF_TOPIC_CHAIN:
            return exact_location_of_topic_chain()
        if self is RepositoryWebrefPerDocRelevanceRatingPageIsAboutChain.DIFFERENT_LOCATION_OF_TOPIC_CHAIN:
            return different_location_of_topic_chain()
