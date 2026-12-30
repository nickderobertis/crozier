

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAccessPointProtoPriority(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/geostore/cleanup/callbacks/\\ ID_DUPLICATE_ACCESS_POINT.cc)
    """

    TYPE_PRIMARY = "TYPE_PRIMARY"
    TYPE_SECONDARY = "TYPE_SECONDARY"

    def visit(
        self, type_primary: typing.Callable[[], T_Result], type_secondary: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreAccessPointProtoPriority.TYPE_PRIMARY:
            return type_primary()
        if self is GeostoreAccessPointProtoPriority.TYPE_SECONDARY:
            return type_secondary()
