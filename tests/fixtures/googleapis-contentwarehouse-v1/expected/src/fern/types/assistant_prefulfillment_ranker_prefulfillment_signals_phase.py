

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase(enum.StrEnum):
    """
    Query understanding phase the intent was produced in.
    """

    QU_PHASE_UNSPECIFIED = "QU_PHASE_UNSPECIFIED"
    QU_PHASE_REQUEST = "QU_PHASE_REQUEST"
    QU_PHASE_QREWRITE = "QU_PHASE_QREWRITE"
    QU_PHASE_QBT = "QU_PHASE_QBT"
    QU_PHASE_PROBE_QUERY = "QU_PHASE_PROBE_QUERY"
    QU_PHASE_MULTI_ACCOUNT = "QU_PHASE_MULTI_ACCOUNT"
    QU_PHASE_CQBT = "QU_PHASE_CQBT"
    QU_PHASE_QBT_RESOLUTION = "QU_PHASE_QBT_RESOLUTION"
    QU_PHASE_HIGH_PRECISION = "QU_PHASE_HIGH_PRECISION"
    QU_PHASE_COMBINED_RBT_RESOLUTION = "QU_PHASE_COMBINED_RBT_RESOLUTION"
    QU_PHASE_ANALYZER_INPUT = "QU_PHASE_ANALYZER_INPUT"
    QU_PHASE_NAGE = "QU_PHASE_NAGE"

    def visit(
        self,
        qu_phase_unspecified: typing.Callable[[], T_Result],
        qu_phase_request: typing.Callable[[], T_Result],
        qu_phase_qrewrite: typing.Callable[[], T_Result],
        qu_phase_qbt: typing.Callable[[], T_Result],
        qu_phase_probe_query: typing.Callable[[], T_Result],
        qu_phase_multi_account: typing.Callable[[], T_Result],
        qu_phase_cqbt: typing.Callable[[], T_Result],
        qu_phase_qbt_resolution: typing.Callable[[], T_Result],
        qu_phase_high_precision: typing.Callable[[], T_Result],
        qu_phase_combined_rbt_resolution: typing.Callable[[], T_Result],
        qu_phase_analyzer_input: typing.Callable[[], T_Result],
        qu_phase_nage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_UNSPECIFIED:
            return qu_phase_unspecified()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_REQUEST:
            return qu_phase_request()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_QREWRITE:
            return qu_phase_qrewrite()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_QBT:
            return qu_phase_qbt()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_PROBE_QUERY:
            return qu_phase_probe_query()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_MULTI_ACCOUNT:
            return qu_phase_multi_account()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_CQBT:
            return qu_phase_cqbt()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_QBT_RESOLUTION:
            return qu_phase_qbt_resolution()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_HIGH_PRECISION:
            return qu_phase_high_precision()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_COMBINED_RBT_RESOLUTION:
            return qu_phase_combined_rbt_resolution()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_ANALYZER_INPUT:
            return qu_phase_analyzer_input()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase.QU_PHASE_NAGE:
            return qu_phase_nage()
