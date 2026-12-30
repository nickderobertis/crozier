

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MustangSnippetsRenderedTokenSection(enum.StrEnum):
    """
    Section and TokenPos of the token.
    """

    UNKNOWN = "UNKNOWN"
    BODY_WITH_SOFT_TOKEN = "BODY_WITH_SOFT_TOKEN"
    GWD = "GWD"
    META = "META"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        body_with_soft_token: typing.Callable[[], T_Result],
        gwd: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MustangSnippetsRenderedTokenSection.UNKNOWN:
            return unknown()
        if self is MustangSnippetsRenderedTokenSection.BODY_WITH_SOFT_TOKEN:
            return body_with_soft_token()
        if self is MustangSnippetsRenderedTokenSection.GWD:
            return gwd()
        if self is MustangSnippetsRenderedTokenSection.META:
            return meta()
