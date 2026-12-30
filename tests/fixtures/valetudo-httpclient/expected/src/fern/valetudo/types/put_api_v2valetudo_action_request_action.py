

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2ValetudoActionRequestAction(enum.StrEnum):
    DISMISS_WELCOME_DIALOG = "dismissWelcomeDialog"
    RESTORE_DEFAULT_CONFIGURATION = "restoreDefaultConfiguration"

    def visit(
        self,
        dismiss_welcome_dialog: typing.Callable[[], T_Result],
        restore_default_configuration: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutApiV2ValetudoActionRequestAction.DISMISS_WELCOME_DIALOG:
            return dismiss_welcome_dialog()
        if self is PutApiV2ValetudoActionRequestAction.RESTORE_DEFAULT_CONFIGURATION:
            return restore_default_configuration()
