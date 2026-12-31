

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MobileVersionCheckStatus(enum.StrEnum):
    SUPPORTED = "supported"
    UPDATE_RECOMMENDED = "update-recommended"
    UPDATE_REQUIRED = "update-required"

    def visit(
        self,
        supported: typing.Callable[[], T_Result],
        update_recommended: typing.Callable[[], T_Result],
        update_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MobileVersionCheckStatus.SUPPORTED:
            return supported()
        if self is MobileVersionCheckStatus.UPDATE_RECOMMENDED:
            return update_recommended()
        if self is MobileVersionCheckStatus.UPDATE_REQUIRED:
            return update_required()
