

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultStoreAuthority(enum.StrEnum):
    AUTHORITATIVE = "authoritative"
    PROJECTION = "projection"
    OBSERVATION = "observation"
    UNKNOWN = "unknown"

    def visit(
        self,
        authoritative: typing.Callable[[], T_Result],
        projection: typing.Callable[[], T_Result],
        observation: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultStoreAuthority.AUTHORITATIVE:
            return authoritative()
        if self is StatusResultStoreAuthority.PROJECTION:
            return projection()
        if self is StatusResultStoreAuthority.OBSERVATION:
            return observation()
        if self is StatusResultStoreAuthority.UNKNOWN:
            return unknown()
