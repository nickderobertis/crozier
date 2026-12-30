

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat(enum.StrEnum):
    """
    PGRP outputs PROD_INTENT_FACTORY intent format by default. See go/intent-conversion-locations-in-sage. Experimental flags can change or make PGRP output additional intents formatted for PORTMON_FULFILLMENT (e.g. with RDs). This is used by the PortMon/ARM dark launch (go/arm-dark-launch-infra). Longer term, this will be replaced by DGS system-internal transformations (go/if-dgs).
    """

    INTENT_FORMAT_UNSPECIFIED = "INTENT_FORMAT_UNSPECIFIED"
    PROD_INTENT_FACTORY = "PROD_INTENT_FACTORY"
    PORTMON_FULFILLMENT = "PORTMON_FULFILLMENT"

    def visit(
        self,
        intent_format_unspecified: typing.Callable[[], T_Result],
        prod_intent_factory: typing.Callable[[], T_Result],
        portmon_fulfillment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat.INTENT_FORMAT_UNSPECIFIED:
            return intent_format_unspecified()
        if self is KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat.PROD_INTENT_FACTORY:
            return prod_intent_factory()
        if self is KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat.PORTMON_FULFILLMENT:
            return portmon_fulfillment()
