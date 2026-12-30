

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMentionRole(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    CONJUNCTION_ITEM = "CONJUNCTION_ITEM"

    def visit(
        self, unspecified: typing.Callable[[], T_Result], conjunction_item: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is NlpSaftMentionRole.UNSPECIFIED:
            return unspecified()
        if self is NlpSaftMentionRole.CONJUNCTION_ITEM:
            return conjunction_item()
