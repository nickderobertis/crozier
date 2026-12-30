

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty(enum.StrEnum):
    NO_PROPERTY = "NO_PROPERTY"
    EQUIVALENT_TOPIC = "EQUIVALENT_TOPIC"
    EQUIVALENT_PROPERTY = "EQUIVALENT_PROPERTY"

    def visit(
        self,
        no_property: typing.Callable[[], T_Result],
        equivalent_topic: typing.Callable[[], T_Result],
        equivalent_property: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty.NO_PROPERTY:
            return no_property()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty.EQUIVALENT_TOPIC:
            return equivalent_topic()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsProperty.EQUIVALENT_PROPERTY:
            return equivalent_property()
