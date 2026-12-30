

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersSensitivitySensitivitySourceItem(enum.StrEnum):
    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    INTENT_CATALOG = "INTENT_CATALOG"
    GENIE_REWRITER = "GENIE_REWRITER"
    FUNCTION_CALL_ARGUMENT_VALUE = "FUNCTION_CALL_ARGUMENT_VALUE"
    ATTENTIONAL_ENTITY = "ATTENTIONAL_ENTITY"
    PII_DETECTOR = "PII_DETECTOR"
    DIALOG_STATE = "DIALOG_STATE"
    ON_DEVICE = "ON_DEVICE"
    FUNCTION_CALL = "FUNCTION_CALL"
    END_OF_QREWRITE = "END_OF_QREWRITE"
    SYSTEM_RESPONSE = "SYSTEM_RESPONSE"
    DIALOG_INTENT_STATE = "DIALOG_INTENT_STATE"
    ANALYZER_POST_PROCESSOR = "ANALYZER_POST_PROCESSOR"
    SAGE = "SAGE"
    ANNOTATION_ARGUMENT_VALUE = "ANNOTATION_ARGUMENT_VALUE"
    DIALOG_INTENT_STATE_INTENT = "DIALOG_INTENT_STATE_INTENT"
    DIALOG_INTENT_STATE_INTENT_CONTEXTUAL = "DIALOG_INTENT_STATE_INTENT_CONTEXTUAL"
    IGDP = "IGDP"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        intent_catalog: typing.Callable[[], T_Result],
        genie_rewriter: typing.Callable[[], T_Result],
        function_call_argument_value: typing.Callable[[], T_Result],
        attentional_entity: typing.Callable[[], T_Result],
        pii_detector: typing.Callable[[], T_Result],
        dialog_state: typing.Callable[[], T_Result],
        on_device: typing.Callable[[], T_Result],
        function_call: typing.Callable[[], T_Result],
        end_of_qrewrite: typing.Callable[[], T_Result],
        system_response: typing.Callable[[], T_Result],
        dialog_intent_state: typing.Callable[[], T_Result],
        analyzer_post_processor: typing.Callable[[], T_Result],
        sage: typing.Callable[[], T_Result],
        annotation_argument_value: typing.Callable[[], T_Result],
        dialog_intent_state_intent: typing.Callable[[], T_Result],
        dialog_intent_state_intent_contextual: typing.Callable[[], T_Result],
        igdp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.UNKNOWN_SOURCE:
            return unknown_source()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.INTENT_CATALOG:
            return intent_catalog()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.GENIE_REWRITER:
            return genie_rewriter()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.FUNCTION_CALL_ARGUMENT_VALUE:
            return function_call_argument_value()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.ATTENTIONAL_ENTITY:
            return attentional_entity()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.PII_DETECTOR:
            return pii_detector()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.DIALOG_STATE:
            return dialog_state()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.ON_DEVICE:
            return on_device()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.FUNCTION_CALL:
            return function_call()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.END_OF_QREWRITE:
            return end_of_qrewrite()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.SYSTEM_RESPONSE:
            return system_response()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.DIALOG_INTENT_STATE:
            return dialog_intent_state()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.ANALYZER_POST_PROCESSOR:
            return analyzer_post_processor()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.SAGE:
            return sage()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.ANNOTATION_ARGUMENT_VALUE:
            return annotation_argument_value()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.DIALOG_INTENT_STATE_INTENT:
            return dialog_intent_state_intent()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.DIALOG_INTENT_STATE_INTENT_CONTEXTUAL:
            return dialog_intent_state_intent_contextual()
        if self is KnowledgeAnswersSensitivitySensitivitySourceItem.IGDP:
            return igdp()
