

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetIdErrorReason(enum.StrEnum):
    """
    Error reason if failed
    """

    DUPLICATE = "duplicate"
    NO_PERMISSION = "no_permission"
    NOT_FOUND = "not_found"

    def visit(
        self,
        duplicate: typing.Callable[[], T_Result],
        no_permission: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetIdErrorReason.DUPLICATE:
            return duplicate()
        if self is AssetIdErrorReason.NO_PERMISSION:
            return no_permission()
        if self is AssetIdErrorReason.NOT_FOUND:
            return not_found()
