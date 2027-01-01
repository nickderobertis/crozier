

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AutocompleteHaNetmasksRequestInterfaceType(enum.StrEnum):
    HA1 = "ha1"
    HA1BACKUP = "ha1-backup"
    HA2 = "ha2"
    HA2BACKUP = "ha2-backup"
    HA3 = "ha3"

    def visit(
        self,
        ha1: typing.Callable[[], T_Result],
        ha1backup: typing.Callable[[], T_Result],
        ha2: typing.Callable[[], T_Result],
        ha2backup: typing.Callable[[], T_Result],
        ha3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AutocompleteHaNetmasksRequestInterfaceType.HA1:
            return ha1()
        if self is AutocompleteHaNetmasksRequestInterfaceType.HA1BACKUP:
            return ha1backup()
        if self is AutocompleteHaNetmasksRequestInterfaceType.HA2:
            return ha2()
        if self is AutocompleteHaNetmasksRequestInterfaceType.HA2BACKUP:
            return ha2backup()
        if self is AutocompleteHaNetmasksRequestInterfaceType.HA3:
            return ha3()
