

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SamlConnectionObject(enum.StrEnum):
    SAML_CONNECTION = "saml_connection"

    def visit(self, saml_connection: typing.Callable[[], T_Result]) -> T_Result:
        if self is SamlConnectionObject.SAML_CONNECTION:
            return saml_connection()
