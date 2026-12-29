

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsSubChannelType(enum.StrEnum):
    """
    More specific classification of the transaction channel
    """

    WEB_BROWSER = "WebBrowser"
    MOBILE_APP = "MobileApp"
    SMART_TV = "SmartTV"
    WEARABLE_DEVICE = "WearableDevice"
    POS_TERMINAL = "POSTerminal"
    ATM = "ATM"
    KIOSK_TERMINAL = "KioskTerminal"
    OTHER = "Other"

    def visit(
        self,
        web_browser: typing.Callable[[], T_Result],
        mobile_app: typing.Callable[[], T_Result],
        smart_tv: typing.Callable[[], T_Result],
        wearable_device: typing.Callable[[], T_Result],
        pos_terminal: typing.Callable[[], T_Result],
        atm: typing.Callable[[], T_Result],
        kiosk_terminal: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionIndicatorsSubChannelType.WEB_BROWSER:
            return web_browser()
        if self is AeTransactionIndicatorsSubChannelType.MOBILE_APP:
            return mobile_app()
        if self is AeTransactionIndicatorsSubChannelType.SMART_TV:
            return smart_tv()
        if self is AeTransactionIndicatorsSubChannelType.WEARABLE_DEVICE:
            return wearable_device()
        if self is AeTransactionIndicatorsSubChannelType.POS_TERMINAL:
            return pos_terminal()
        if self is AeTransactionIndicatorsSubChannelType.ATM:
            return atm()
        if self is AeTransactionIndicatorsSubChannelType.KIOSK_TERMINAL:
            return kiosk_terminal()
        if self is AeTransactionIndicatorsSubChannelType.OTHER:
            return other()
