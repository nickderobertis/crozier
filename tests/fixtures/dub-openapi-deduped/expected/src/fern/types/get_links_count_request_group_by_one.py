

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetLinksCountRequestGroupByOne(enum.StrEnum):
    TAG_ID = "tagId"

    def visit(self, tag_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLinksCountRequestGroupByOne.TAG_ID:
            return tag_id()
