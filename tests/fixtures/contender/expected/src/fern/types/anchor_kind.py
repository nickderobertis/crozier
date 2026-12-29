

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnchorKind(enum.StrEnum):
    """
    What a review thread is pinned to. Anchors are *stable ids*, never array indices.
    """

    BULLET = "bullet"
    ITEM = "item"
    SECTION = "section"
    SUMMARY = "summary"

    def visit(
        self,
        bullet: typing.Callable[[], T_Result],
        item: typing.Callable[[], T_Result],
        section: typing.Callable[[], T_Result],
        summary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnchorKind.BULLET:
            return bullet()
        if self is AnchorKind.ITEM:
            return item()
        if self is AnchorKind.SECTION:
            return section()
        if self is AnchorKind.SUMMARY:
            return summary()
