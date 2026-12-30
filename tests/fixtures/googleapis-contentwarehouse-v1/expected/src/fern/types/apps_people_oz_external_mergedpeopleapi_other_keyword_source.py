

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiOtherKeywordSource(enum.StrEnum):
    SOURCE_UNKNOWN = "SOURCE_UNKNOWN"
    OUTLOOK = "OUTLOOK"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        source_unknown: typing.Callable[[], T_Result],
        outlook: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiOtherKeywordSource.SOURCE_UNKNOWN:
            return source_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiOtherKeywordSource.OUTLOOK:
            return outlook()
        if self is AppsPeopleOzExternalMergedpeopleapiOtherKeywordSource.CUSTOM:
            return custom()
