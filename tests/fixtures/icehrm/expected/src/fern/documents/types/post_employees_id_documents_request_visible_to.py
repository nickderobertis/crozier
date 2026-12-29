

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostEmployeesIdDocumentsRequestVisibleTo(enum.StrEnum):
    OWNER = "Owner"
    OWNER_ONLY = "Owner Only"
    MANAGER = "Manager"
    ADMIN = "Admin"

    def visit(
        self,
        owner: typing.Callable[[], T_Result],
        owner_only: typing.Callable[[], T_Result],
        manager: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostEmployeesIdDocumentsRequestVisibleTo.OWNER:
            return owner()
        if self is PostEmployeesIdDocumentsRequestVisibleTo.OWNER_ONLY:
            return owner_only()
        if self is PostEmployeesIdDocumentsRequestVisibleTo.MANAGER:
            return manager()
        if self is PostEmployeesIdDocumentsRequestVisibleTo.ADMIN:
            return admin()
