

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InteractionType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    VIEW = "VIEW"
    EDIT = "EDIT"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        view: typing.Callable[[], T_Result],
        edit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InteractionType.UNSPECIFIED:
            return unspecified()
        if self is InteractionType.VIEW:
            return view()
        if self is InteractionType.EDIT:
            return edit()
