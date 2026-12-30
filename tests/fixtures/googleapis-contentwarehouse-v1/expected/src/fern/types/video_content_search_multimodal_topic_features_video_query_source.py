

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchMultimodalTopicFeaturesVideoQuerySource(enum.StrEnum):
    """
    How the query was generated.
    """

    UNKNOWN_QUERY_SOURCE = "UNKNOWN_QUERY_SOURCE"
    NAVBOOST_ANCHOR = "NAVBOOST_ANCHOR"
    ORACLE = "ORACLE"
    GENERATED_NAVBOOST_ANCHOR = "GENERATED_NAVBOOST_ANCHOR"
    GENERATED_AQUARIUM_RETRIEVAL = "GENERATED_AQUARIUM_RETRIEVAL"
    ORACLE_PER_RESULT = "ORACLE_PER_RESULT"
    ENTITY_ANCHOR = "ENTITY_ANCHOR"
    PRODUCT_ANCHOR = "PRODUCT_ANCHOR"
    ANCHOR = "ANCHOR"
    RANKEMBED_GENERATED_NAVBOOST_ANCHOR = "RANKEMBED_GENERATED_NAVBOOST_ANCHOR"
    GENERATED_ORACLE_ANCHOR = "GENERATED_ORACLE_ANCHOR"

    def visit(
        self,
        unknown_query_source: typing.Callable[[], T_Result],
        navboost_anchor: typing.Callable[[], T_Result],
        oracle: typing.Callable[[], T_Result],
        generated_navboost_anchor: typing.Callable[[], T_Result],
        generated_aquarium_retrieval: typing.Callable[[], T_Result],
        oracle_per_result: typing.Callable[[], T_Result],
        entity_anchor: typing.Callable[[], T_Result],
        product_anchor: typing.Callable[[], T_Result],
        anchor: typing.Callable[[], T_Result],
        rankembed_generated_navboost_anchor: typing.Callable[[], T_Result],
        generated_oracle_anchor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.UNKNOWN_QUERY_SOURCE:
            return unknown_query_source()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.NAVBOOST_ANCHOR:
            return navboost_anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.ORACLE:
            return oracle()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.GENERATED_NAVBOOST_ANCHOR:
            return generated_navboost_anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.GENERATED_AQUARIUM_RETRIEVAL:
            return generated_aquarium_retrieval()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.ORACLE_PER_RESULT:
            return oracle_per_result()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.ENTITY_ANCHOR:
            return entity_anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.PRODUCT_ANCHOR:
            return product_anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.ANCHOR:
            return anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.RANKEMBED_GENERATED_NAVBOOST_ANCHOR:
            return rankembed_generated_navboost_anchor()
        if self is VideoContentSearchMultimodalTopicFeaturesVideoQuerySource.GENERATED_ORACLE_ANCHOR:
            return generated_oracle_anchor()
