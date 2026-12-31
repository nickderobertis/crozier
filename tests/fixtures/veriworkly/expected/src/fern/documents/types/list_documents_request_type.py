

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListDocumentsRequestType(enum.StrEnum):
    RESUME = "RESUME"
    COVER_LETTER = "COVER_LETTER"
    PORTFOLIO = "PORTFOLIO"
    LINK_IN_BIO = "LINK_IN_BIO"

    def visit(
        self,
        resume: typing.Callable[[], T_Result],
        cover_letter: typing.Callable[[], T_Result],
        portfolio: typing.Callable[[], T_Result],
        link_in_bio: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListDocumentsRequestType.RESUME:
            return resume()
        if self is ListDocumentsRequestType.COVER_LETTER:
            return cover_letter()
        if self is ListDocumentsRequestType.PORTFOLIO:
            return portfolio()
        if self is ListDocumentsRequestType.LINK_IN_BIO:
            return link_in_bio()
