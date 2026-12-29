

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthMethodConfigurationTypes(enum.StrEnum):
    """
    Enum to authentication methods configuration types
    """

    EAPPEAP = "eappeap"
    EAPTTLS = "eapttls"
    EAPTLS = "eaptls"
    PSK = "psk"
    OPEN = "open"

    def visit(
        self,
        eappeap: typing.Callable[[], T_Result],
        eapttls: typing.Callable[[], T_Result],
        eaptls: typing.Callable[[], T_Result],
        psk: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthMethodConfigurationTypes.EAPPEAP:
            return eappeap()
        if self is AuthMethodConfigurationTypes.EAPTTLS:
            return eapttls()
        if self is AuthMethodConfigurationTypes.EAPTLS:
            return eaptls()
        if self is AuthMethodConfigurationTypes.PSK:
            return psk()
        if self is AuthMethodConfigurationTypes.OPEN:
            return open()
