

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostEmployeesIdDocumentsRequestStatus(enum.StrEnum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"
    DRAFT = "Draft"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostEmployeesIdDocumentsRequestStatus.ACTIVE:
            return active()
        if self is PostEmployeesIdDocumentsRequestStatus.INACTIVE:
            return inactive()
        if self is PostEmployeesIdDocumentsRequestStatus.DRAFT:
            return draft()
