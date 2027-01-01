

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetTypeResponseType(enum.StrEnum):
    ALGO_ASSET = "ALGO_ASSET"
    BASE_ASSET = "BASE_ASSET"
    BEP20 = "BEP20"
    COMPOUND = "COMPOUND"
    ERC20 = "ERC20"
    FIAT = "FIAT"
    SOL_ASSET = "SOL_ASSET"
    TRON_TRC20 = "TRON_TRC20"
    XLM_ASSET = "XLM_ASSET"
    XDB_ASSET = "XDB_ASSET"

    def visit(
        self,
        algo_asset: typing.Callable[[], T_Result],
        base_asset: typing.Callable[[], T_Result],
        bep20: typing.Callable[[], T_Result],
        compound: typing.Callable[[], T_Result],
        erc20: typing.Callable[[], T_Result],
        fiat: typing.Callable[[], T_Result],
        sol_asset: typing.Callable[[], T_Result],
        tron_trc20: typing.Callable[[], T_Result],
        xlm_asset: typing.Callable[[], T_Result],
        xdb_asset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetTypeResponseType.ALGO_ASSET:
            return algo_asset()
        if self is AssetTypeResponseType.BASE_ASSET:
            return base_asset()
        if self is AssetTypeResponseType.BEP20:
            return bep20()
        if self is AssetTypeResponseType.COMPOUND:
            return compound()
        if self is AssetTypeResponseType.ERC20:
            return erc20()
        if self is AssetTypeResponseType.FIAT:
            return fiat()
        if self is AssetTypeResponseType.SOL_ASSET:
            return sol_asset()
        if self is AssetTypeResponseType.TRON_TRC20:
            return tron_trc20()
        if self is AssetTypeResponseType.XLM_ASSET:
            return xlm_asset()
        if self is AssetTypeResponseType.XDB_ASSET:
            return xdb_asset()
