

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EntityTagsMatch(enum.StrEnum):
    """
    Entity tags match choices.
    """

    ALL = "all"
    ANY = "any"

    def visit(self, all_: typing.Callable[[], T_Result], any: typing.Callable[[], T_Result]) -> T_Result:
        if self is EntityTagsMatch.ALL:
            return all_()
        if self is EntityTagsMatch.ANY:
            return any()
