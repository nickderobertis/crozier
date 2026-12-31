

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeTypeEnum(enum.StrEnum):
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeTypeEnum.CREATE:
            return create()
        if self is ChangeTypeEnum.UPDATE:
            return update()
        if self is ChangeTypeEnum.DELETE:
            return delete()
        if self is ChangeTypeEnum.UNKNOWN:
            return unknown()
