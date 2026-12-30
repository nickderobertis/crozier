

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsdcCluster(enum.StrEnum):
    ETHEREUM_MAINNET = "ethereum_mainnet"
    ETHEREUM_ROPSTEN = "ethereum_ropsten"
    ETHEREUM_RINKEBY = "ethereum_rinkeby"
    ETHEREUM_TESTNET = "ethereum_testnet"
    ETHEREUM_LOCAL = "ethereum_local"
    OTHER = "other"

    def visit(
        self,
        ethereum_mainnet: typing.Callable[[], T_Result],
        ethereum_ropsten: typing.Callable[[], T_Result],
        ethereum_rinkeby: typing.Callable[[], T_Result],
        ethereum_testnet: typing.Callable[[], T_Result],
        ethereum_local: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsdcCluster.ETHEREUM_MAINNET:
            return ethereum_mainnet()
        if self is UsdcCluster.ETHEREUM_ROPSTEN:
            return ethereum_ropsten()
        if self is UsdcCluster.ETHEREUM_RINKEBY:
            return ethereum_rinkeby()
        if self is UsdcCluster.ETHEREUM_TESTNET:
            return ethereum_testnet()
        if self is UsdcCluster.ETHEREUM_LOCAL:
            return ethereum_local()
        if self is UsdcCluster.OTHER:
            return other()
