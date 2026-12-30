

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtraSnippetInfoResponseTidbitType(enum.StrEnum):
    TIDBIT = "TIDBIT"
    BODY = "BODY"
    META = "META"
    GWD = "GWD"
    FULL = "FULL"
    ANCHOR = "ANCHOR"

    def visit(
        self,
        tidbit: typing.Callable[[], T_Result],
        body: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
        gwd: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        anchor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExtraSnippetInfoResponseTidbitType.TIDBIT:
            return tidbit()
        if self is ExtraSnippetInfoResponseTidbitType.BODY:
            return body()
        if self is ExtraSnippetInfoResponseTidbitType.META:
            return meta()
        if self is ExtraSnippetInfoResponseTidbitType.GWD:
            return gwd()
        if self is ExtraSnippetInfoResponseTidbitType.FULL:
            return full()
        if self is ExtraSnippetInfoResponseTidbitType.ANCHOR:
            return anchor()
