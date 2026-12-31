

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityAction(enum.StrEnum):
    """
    Action that was performed.
    """

    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    LOGIN = "login"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        login: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActivityAction.CREATE:
            return create()
        if self is ActivityAction.UPDATE:
            return update()
        if self is ActivityAction.DELETE:
            return delete()
        if self is ActivityAction.LOGIN:
            return login()
