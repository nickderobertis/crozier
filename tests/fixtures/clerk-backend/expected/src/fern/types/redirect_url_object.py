

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RedirectUrlObject(enum.StrEnum):
    REDIRECT_URL = "redirect_url"

    def visit(self, redirect_url: typing.Callable[[], T_Result]) -> T_Result:
        if self is RedirectUrlObject.REDIRECT_URL:
            return redirect_url()
