

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Scheme(enum.StrEnum):
    HTTP = "http"
    HTTPS = "https"

    def visit(self, http: typing.Callable[[], T_Result], https: typing.Callable[[], T_Result]) -> T_Result:
        if self is Scheme.HTTP:
            return http()
        if self is Scheme.HTTPS:
            return https()
