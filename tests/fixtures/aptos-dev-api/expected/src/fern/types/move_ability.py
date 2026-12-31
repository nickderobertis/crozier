

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MoveAbility(enum.StrEnum):
    """
    Abilities are a typing feature in Move that control what actions are permissible for values of a given type.

    See [doc](https://diem.github.io/move/abilities.html) for more details.
    """

    COPY = "copy"
    DROP = "drop"
    STORE = "store"
    KEY = "key"

    def visit(
        self,
        copy: typing.Callable[[], T_Result],
        drop: typing.Callable[[], T_Result],
        store: typing.Callable[[], T_Result],
        key: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MoveAbility.COPY:
            return copy()
        if self is MoveAbility.DROP:
            return drop()
        if self is MoveAbility.STORE:
            return store()
        if self is MoveAbility.KEY:
            return key()
