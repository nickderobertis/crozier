

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EntityType(enum.StrEnum):
    FOLDER = "FOLDER"
    ACCOUNT = "ACCOUNT"
    ORG = "ORG"

    def visit(
        self,
        folder: typing.Callable[[], T_Result],
        account: typing.Callable[[], T_Result],
        org: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EntityType.FOLDER:
            return folder()
        if self is EntityType.ACCOUNT:
            return account()
        if self is EntityType.ORG:
            return org()
