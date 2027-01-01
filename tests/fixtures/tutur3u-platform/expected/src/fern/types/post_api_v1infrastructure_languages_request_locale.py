

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiV1InfrastructureLanguagesRequestLocale(enum.StrEnum):
    EN = "en"
    VI = "vi"

    def visit(self, en: typing.Callable[[], T_Result], vi: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApiV1InfrastructureLanguagesRequestLocale.EN:
            return en()
        if self is PostApiV1InfrastructureLanguagesRequestLocale.VI:
            return vi()
