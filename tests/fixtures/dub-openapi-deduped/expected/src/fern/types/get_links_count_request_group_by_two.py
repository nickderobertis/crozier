

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetLinksCountRequestGroupByTwo(enum.StrEnum):
    USER_ID = "userId"

    def visit(self, user_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLinksCountRequestGroupByTwo.USER_ID:
            return user_id()
