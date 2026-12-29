

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsTryBestDetectedPropertiesAction(enum.StrEnum):
    EDIT = "edit"
    VERIFY = "verify"

    def visit(self, edit: typing.Callable[[], T_Result], verify: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMetricsTryBestDetectedPropertiesAction.EDIT:
            return edit()
        if self is EventMetricsTryBestDetectedPropertiesAction.VERIFY:
            return verify()
