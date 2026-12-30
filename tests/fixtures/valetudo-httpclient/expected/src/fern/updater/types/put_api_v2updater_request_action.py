

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2UpdaterRequestAction(enum.StrEnum):
    CHECK = "check"
    DOWNLOAD = "download"
    APPLY = "apply"

    def visit(
        self,
        check: typing.Callable[[], T_Result],
        download: typing.Callable[[], T_Result],
        apply: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutApiV2UpdaterRequestAction.CHECK:
            return check()
        if self is PutApiV2UpdaterRequestAction.DOWNLOAD:
            return download()
        if self is PutApiV2UpdaterRequestAction.APPLY:
            return apply()
