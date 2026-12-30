

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocalsearchProtoInternalFoodOrderingActionMetadataActionType(enum.StrEnum):
    """
    The action type of this action metadata.
    """

    UNKNOWN_ACTION_TYPE = "UNKNOWN_ACTION_TYPE"
    E2E = "E2E"
    TOA = "TOA"
    AUTOBOT = "AUTOBOT"
    PAS = "PAS"

    def visit(
        self,
        unknown_action_type: typing.Callable[[], T_Result],
        e2e: typing.Callable[[], T_Result],
        toa: typing.Callable[[], T_Result],
        autobot: typing.Callable[[], T_Result],
        pas: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataActionType.UNKNOWN_ACTION_TYPE:
            return unknown_action_type()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataActionType.E2E:
            return e2e()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataActionType.TOA:
            return toa()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataActionType.AUTOBOT:
            return autobot()
        if self is LocalsearchProtoInternalFoodOrderingActionMetadataActionType.PAS:
            return pas()
