

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssignedTo(enum.StrEnum):
    """
    Party responsible for requirement fulfillment
    """

    REQUESTER = "REQUESTER"
    PROVIDER = "PROVIDER"
    EXTERNAL = "EXTERNAL"

    def visit(
        self,
        requester: typing.Callable[[], T_Result],
        provider: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssignedTo.REQUESTER:
            return requester()
        if self is AssignedTo.PROVIDER:
            return provider()
        if self is AssignedTo.EXTERNAL:
            return external()
