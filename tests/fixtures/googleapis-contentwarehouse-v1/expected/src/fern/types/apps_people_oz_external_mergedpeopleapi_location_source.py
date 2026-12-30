

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiLocationSource(enum.StrEnum):
    """
    Value indicates the origin of this location information.
    """

    UNKNOWN = "UNKNOWN"
    EXPLICIT = "EXPLICIT"
    INFERRED = "INFERRED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        explicit: typing.Callable[[], T_Result],
        inferred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiLocationSource.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiLocationSource.EXPLICIT:
            return explicit()
        if self is AppsPeopleOzExternalMergedpeopleapiLocationSource.INFERRED:
            return inferred()
