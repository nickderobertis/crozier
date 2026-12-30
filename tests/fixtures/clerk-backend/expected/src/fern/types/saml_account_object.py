

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SamlAccountObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    SAML_ACCOUNT = "saml_account"

    def visit(self, saml_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is SamlAccountObject.SAML_ACCOUNT:
            return saml_account()
