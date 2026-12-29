

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PagePageType(enum.StrEnum):
    """
    Type of Page
    """

    SINGLE_URL = "single_url"
    URL_SET = "url_set"
    GLOBAL = "global"

    def visit(
        self,
        single_url: typing.Callable[[], T_Result],
        url_set: typing.Callable[[], T_Result],
        global_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PagePageType.SINGLE_URL:
            return single_url()
        if self is PagePageType.URL_SET:
            return url_set()
        if self is PagePageType.GLOBAL:
            return global_()
