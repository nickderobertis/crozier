

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemProtocol(enum.StrEnum):
    """
    Type of protocol that was used to decode this item.
    """

    ALTBEACON = "altbeacon"
    UNIWEAR = "uniwear"
    NFC = "nfc"
    GENERIC = "generic"
    EDDYSTONE = "eddystone"
    EPCGEN2 = "epcgen2"
    IBEACON = "ibeacon"
    NANOBLE = "nanoble"

    def visit(
        self,
        altbeacon: typing.Callable[[], T_Result],
        uniwear: typing.Callable[[], T_Result],
        nfc: typing.Callable[[], T_Result],
        generic: typing.Callable[[], T_Result],
        eddystone: typing.Callable[[], T_Result],
        epcgen2: typing.Callable[[], T_Result],
        ibeacon: typing.Callable[[], T_Result],
        nanoble: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemProtocol.ALTBEACON:
            return altbeacon()
        if self is ItemProtocol.UNIWEAR:
            return uniwear()
        if self is ItemProtocol.NFC:
            return nfc()
        if self is ItemProtocol.GENERIC:
            return generic()
        if self is ItemProtocol.EDDYSTONE:
            return eddystone()
        if self is ItemProtocol.EPCGEN2:
            return epcgen2()
        if self is ItemProtocol.IBEACON:
            return ibeacon()
        if self is ItemProtocol.NANOBLE:
            return nanoble()
