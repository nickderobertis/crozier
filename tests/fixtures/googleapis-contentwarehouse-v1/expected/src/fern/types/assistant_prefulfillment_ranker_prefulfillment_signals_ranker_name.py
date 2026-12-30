

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName(enum.StrEnum):
    """
    Used in HGR to modify the ranker based on input experimental flag and intent name.
    """

    RANKER_NAME_UNSPECIFIED = "RANKER_NAME_UNSPECIFIED"
    RANKER_NAME_GROUNDING_RANKER = "RANKER_NAME_GROUNDING_RANKER"
    RANKER_NAME_GROUNDING_RANKER_V4 = "RANKER_NAME_GROUNDING_RANKER_V4"

    def visit(
        self,
        ranker_name_unspecified: typing.Callable[[], T_Result],
        ranker_name_grounding_ranker: typing.Callable[[], T_Result],
        ranker_name_grounding_ranker_v4: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName.RANKER_NAME_UNSPECIFIED:
            return ranker_name_unspecified()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName.RANKER_NAME_GROUNDING_RANKER:
            return ranker_name_grounding_ranker()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName.RANKER_NAME_GROUNDING_RANKER_V4:
            return ranker_name_grounding_ranker_v4()
