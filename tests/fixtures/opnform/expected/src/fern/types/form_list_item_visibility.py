

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormListItemVisibility(enum.StrEnum):
    """
    The current visibility state of the form.
    """

    PUBLIC = "public"
    DRAFT = "draft"
    CLOSED = "closed"

    def visit(
        self,
        public: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormListItemVisibility.PUBLIC:
            return public()
        if self is FormListItemVisibility.DRAFT:
            return draft()
        if self is FormListItemVisibility.CLOSED:
            return closed()
