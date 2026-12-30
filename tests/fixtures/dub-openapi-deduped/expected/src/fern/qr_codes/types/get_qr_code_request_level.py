

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetQrCodeRequestLevel(enum.StrEnum):
    """
    The level of error correction to use for the QR code. Defaults to `L` if not provided.
    """

    L = "L"
    M = "M"
    Q = "Q"
    H = "H"

    def visit(
        self,
        l: typing.Callable[[], T_Result],
        m: typing.Callable[[], T_Result],
        q: typing.Callable[[], T_Result],
        h: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetQrCodeRequestLevel.L:
            return l()
        if self is GetQrCodeRequestLevel.M:
            return m()
        if self is GetQrCodeRequestLevel.Q:
            return q()
        if self is GetQrCodeRequestLevel.H:
            return h()
