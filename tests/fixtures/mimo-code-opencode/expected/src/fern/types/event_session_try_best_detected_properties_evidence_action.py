

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionTryBestDetectedPropertiesEvidenceAction(enum.StrEnum):
    EDIT = "edit"
    VERIFY = "verify"

    def visit(self, edit: typing.Callable[[], T_Result], verify: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionTryBestDetectedPropertiesEvidenceAction.EDIT:
            return edit()
        if self is EventSessionTryBestDetectedPropertiesEvidenceAction.VERIFY:
            return verify()
