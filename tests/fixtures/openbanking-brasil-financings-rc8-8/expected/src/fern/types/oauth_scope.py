

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    FINANCINGS = "financings"
    """
    Escopo necessário para acesso à API Financings. O controle dos endpoints específicos é feito via permissions.
    """

    def visit(self, financings: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthScope.FINANCINGS:
            return financings()
