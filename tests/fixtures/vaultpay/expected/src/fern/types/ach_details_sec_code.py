

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AchDetailsSecCode(enum.StrEnum):
    """
    NACHA Standard Entry Class code:
    - `CCD` — Corporate Credit or Debit
    - `PPD` — Prearranged Payment and Deposit
    - `WEB` — Internet-initiated
    - `TEL` — Telephone-initiated
    """

    CCD = "CCD"
    PPD = "PPD"
    WEB = "WEB"
    TEL = "TEL"

    def visit(
        self,
        ccd: typing.Callable[[], T_Result],
        ppd: typing.Callable[[], T_Result],
        web: typing.Callable[[], T_Result],
        tel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AchDetailsSecCode.CCD:
            return ccd()
        if self is AchDetailsSecCode.PPD:
            return ppd()
        if self is AchDetailsSecCode.WEB:
            return web()
        if self is AchDetailsSecCode.TEL:
            return tel()
