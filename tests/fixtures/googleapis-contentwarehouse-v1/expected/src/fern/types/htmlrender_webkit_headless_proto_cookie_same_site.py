

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoCookieSameSite(enum.StrEnum):
    SAME_SITE_UNSPECIFIED = "SAME_SITE_UNSPECIFIED"
    SAME_SITE_LAX = "SAME_SITE_LAX"
    SAME_SITE_STRICT = "SAME_SITE_STRICT"
    SAME_SITE_NONE = "SAME_SITE_NONE"

    def visit(
        self,
        same_site_unspecified: typing.Callable[[], T_Result],
        same_site_lax: typing.Callable[[], T_Result],
        same_site_strict: typing.Callable[[], T_Result],
        same_site_none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoCookieSameSite.SAME_SITE_UNSPECIFIED:
            return same_site_unspecified()
        if self is HtmlrenderWebkitHeadlessProtoCookieSameSite.SAME_SITE_LAX:
            return same_site_lax()
        if self is HtmlrenderWebkitHeadlessProtoCookieSameSite.SAME_SITE_STRICT:
            return same_site_strict()
        if self is HtmlrenderWebkitHeadlessProtoCookieSameSite.SAME_SITE_NONE:
            return same_site_none()
