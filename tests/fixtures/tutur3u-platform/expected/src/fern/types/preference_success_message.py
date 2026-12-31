

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreferenceSuccessMessage(enum.StrEnum):
    SUCCESS = "Success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreferenceSuccessMessage.SUCCESS:
            return success()
