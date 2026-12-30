

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetLinksCountRequestGroupByZero(enum.StrEnum):
    DOMAIN = "domain"

    def visit(self, domain: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLinksCountRequestGroupByZero.DOMAIN:
            return domain()
