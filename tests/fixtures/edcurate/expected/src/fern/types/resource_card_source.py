

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceCardSource(enum.StrEnum):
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
        if self is ResourceCardSource.DDGS:
            return ddgs()
        if self is ResourceCardSource.YOUTUBE:
            return youtube()
        if self is ResourceCardSource.OPENALEX:
            return openalex()
        if self is ResourceCardSource.CUSTOM:
            return custom()
