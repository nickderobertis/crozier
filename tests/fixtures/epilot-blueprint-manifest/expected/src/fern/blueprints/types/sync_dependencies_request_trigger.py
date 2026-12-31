

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SyncDependenciesRequestTrigger(enum.StrEnum):
    MANUAL = "manual"
    PRE_SYNC = "pre_sync"
    POST_REVERT = "post_revert"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        pre_sync: typing.Callable[[], T_Result],
        post_revert: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncDependenciesRequestTrigger.MANUAL:
            return manual()
        if self is SyncDependenciesRequestTrigger.PRE_SYNC:
            return pre_sync()
        if self is SyncDependenciesRequestTrigger.POST_REVERT:
            return post_revert()
