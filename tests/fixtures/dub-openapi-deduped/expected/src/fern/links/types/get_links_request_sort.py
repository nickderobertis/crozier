

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLinksRequestSort(enum.StrEnum):
    """
    The field to sort the links by. The default is `createdAt`, and sort order is always descending.
    """

    CREATED_AT = "createdAt"
    CLICKS = "clicks"
    LAST_CLICKED = "lastClicked"

    def visit(
        self,
        created_at: typing.Callable[[], T_Result],
        clicks: typing.Callable[[], T_Result],
        last_clicked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetLinksRequestSort.CREATED_AT:
            return created_at()
        if self is GetLinksRequestSort.CLICKS:
            return clicks()
        if self is GetLinksRequestSort.LAST_CLICKED:
            return last_clicked()
