

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc(enum.StrEnum):
    NO_MDVC = "NO_MDVC"
    MDVC_SPECIALIZATION_OF = "MDVC_SPECIALIZATION_OF"
    MDVC_GENERALIZATION_OF = "MDVC_GENERALIZATION_OF"
    MDVC_DIMENSION_VALUE = "MDVC_DIMENSION_VALUE"
    MDVC_DIMENSION_VALUE_OF = "MDVC_DIMENSION_VALUE_OF"
    MDVC_RESOLUTION = "MDVC_RESOLUTION"
    MDVC_EXPANDED_OUTPUT = "MDVC_EXPANDED_OUTPUT"

    def visit(
        self,
        no_mdvc: typing.Callable[[], T_Result],
        mdvc_specialization_of: typing.Callable[[], T_Result],
        mdvc_generalization_of: typing.Callable[[], T_Result],
        mdvc_dimension_value: typing.Callable[[], T_Result],
        mdvc_dimension_value_of: typing.Callable[[], T_Result],
        mdvc_resolution: typing.Callable[[], T_Result],
        mdvc_expanded_output: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.NO_MDVC:
            return no_mdvc()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_SPECIALIZATION_OF:
            return mdvc_specialization_of()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_GENERALIZATION_OF:
            return mdvc_generalization_of()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_DIMENSION_VALUE:
            return mdvc_dimension_value()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_DIMENSION_VALUE_OF:
            return mdvc_dimension_value_of()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_RESOLUTION:
            return mdvc_resolution()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsMdvc.MDVC_EXPANDED_OUTPUT:
            return mdvc_expanded_output()
