

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignatureType(enum.StrEnum):
    LEGACY_ED25519 = "legacyED25519"
    ED25519 = "ed25519"
    RCD1 = "rcd1"
    BTC = "btc"
    BTCLEGACY = "btclegacy"
    ETH = "eth"
    DELEGATED = "delegated"
    AUTHORITY = "authority"

    def visit(
        self,
        legacy_ed25519: typing.Callable[[], T_Result],
        ed25519: typing.Callable[[], T_Result],
        rcd1: typing.Callable[[], T_Result],
        btc: typing.Callable[[], T_Result],
        btclegacy: typing.Callable[[], T_Result],
        eth: typing.Callable[[], T_Result],
        delegated: typing.Callable[[], T_Result],
        authority: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignatureType.LEGACY_ED25519:
            return legacy_ed25519()
        if self is SignatureType.ED25519:
            return ed25519()
        if self is SignatureType.RCD1:
            return rcd1()
        if self is SignatureType.BTC:
            return btc()
        if self is SignatureType.BTCLEGACY:
            return btclegacy()
        if self is SignatureType.ETH:
            return eth()
        if self is SignatureType.DELEGATED:
            return delegated()
        if self is SignatureType.AUTHORITY:
            return authority()
