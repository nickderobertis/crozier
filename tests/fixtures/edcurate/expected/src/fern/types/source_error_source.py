

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourceErrorSource(enum.StrEnum):
    DDGS = "ddgs"
    YOUTUBE = "youtube"
    OPENALEX = "openalex"
    CUSTOM = "custom"

    def visit(
        self,
        ddgs: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        openalex: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SourceErrorSource.DDGS:
            return ddgs()
        if self is SourceErrorSource.YOUTUBE:
            return youtube()
        if self is SourceErrorSource.OPENALEX:
            return openalex()
        if self is SourceErrorSource.CUSTOM:
            return custom()
