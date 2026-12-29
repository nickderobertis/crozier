

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TableOverviewStartedStatus(enum.StrEnum):
    """
    `already_running` means another reader asked first and the same row will answer both. Either way the client polls the GET.
    """

    GENERATING = "generating"
    ALREADY_RUNNING = "already_running"

    def visit(
        self, generating: typing.Callable[[], T_Result], already_running: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is TableOverviewStartedStatus.GENERATING:
            return generating()
        if self is TableOverviewStartedStatus.ALREADY_RUNNING:
            return already_running()
