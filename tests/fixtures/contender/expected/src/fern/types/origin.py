

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Origin(enum.StrEnum):
    """
    Provenance of a tailored bullet — net-new always requires sign-off (invariant 2).
    """

    VERBATIM = "verbatim"
    REWORDED = "reworded"
    NET_NEW = "net-new"

    def visit(
        self,
        verbatim: typing.Callable[[], T_Result],
        reworded: typing.Callable[[], T_Result],
        net_new: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Origin.VERBATIM:
            return verbatim()
        if self is Origin.REWORDED:
            return reworded()
        if self is Origin.NET_NEW:
            return net_new()
