

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger(enum.StrEnum):
    NONE_FREEFOLKS_TRIGGER = "NONE_FREEFOLKS_TRIGGER"
    LOW_CONF_FREEFOLKS_TRIGGER = "LOW_CONF_FREEFOLKS_TRIGGER"
    HIGH_CONF_FREEFOLKS_TRIGGER = "HIGH_CONF_FREEFOLKS_TRIGGER"

    def visit(
        self,
        none_freefolks_trigger: typing.Callable[[], T_Result],
        low_conf_freefolks_trigger: typing.Callable[[], T_Result],
        high_conf_freefolks_trigger: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger.NONE_FREEFOLKS_TRIGGER:
            return none_freefolks_trigger()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger.LOW_CONF_FREEFOLKS_TRIGGER:
            return low_conf_freefolks_trigger()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger.HIGH_CONF_FREEFOLKS_TRIGGER:
            return high_conf_freefolks_trigger()
