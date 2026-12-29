

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiFluidActionsSupportStateSyncMethod(enum.StrEnum):
    """
    Specifies the params proto that Fluid Actions uses to sync state with server.
    """

    STATE_SYNC_METHOD_UNSPECIFIED = "STATE_SYNC_METHOD_UNSPECIFIED"
    DIALOG_STATE_PARAMS = "DIALOG_STATE_PARAMS"

    def visit(
        self,
        state_sync_method_unspecified: typing.Callable[[], T_Result],
        dialog_state_params: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiFluidActionsSupportStateSyncMethod.STATE_SYNC_METHOD_UNSPECIFIED:
            return state_sync_method_unspecified()
        if self is AssistantApiFluidActionsSupportStateSyncMethod.DIALOG_STATE_PARAMS:
            return dialog_state_params()
