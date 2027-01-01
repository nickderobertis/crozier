

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyStatus(enum.StrEnum):
    """
    * SUCCESS - success
    * UNVALIDATED - not validated yet
    * INVALID_CONFIGURATION - at least one rule is invalid
    * PENDING - pending approval
    * PENDING_CONSOLE_APPROVAL - pending approval from the console app
    * AWAITING_QUORUM - pending quorum approval
    * UNHANDLED_ERROR - unhandled error
    """

    SUCCESS = "SUCCESS"
    UNVALIDATED = "UNVALIDATED"
    INVALID_CONFIGURATION = "INVALID_CONFIGURATION"
    PENDING = "PENDING"
    PENDING_CONSOLE_APPROVAL = "PENDING_CONSOLE_APPROVAL"
    AWAITING_QUORUM = "AWAITING_QUORUM"
    UNHANDLED_ERROR = "UNHANDLED_ERROR"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        unvalidated: typing.Callable[[], T_Result],
        invalid_configuration: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        pending_console_approval: typing.Callable[[], T_Result],
        awaiting_quorum: typing.Callable[[], T_Result],
        unhandled_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyStatus.SUCCESS:
            return success()
        if self is PolicyStatus.UNVALIDATED:
            return unvalidated()
        if self is PolicyStatus.INVALID_CONFIGURATION:
            return invalid_configuration()
        if self is PolicyStatus.PENDING:
            return pending()
        if self is PolicyStatus.PENDING_CONSOLE_APPROVAL:
            return pending_console_approval()
        if self is PolicyStatus.AWAITING_QUORUM:
            return awaiting_quorum()
        if self is PolicyStatus.UNHANDLED_ERROR:
            return unhandled_error()
